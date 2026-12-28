# `colmat-kernels-large` on `evo2-zen5-16c-smt-off`

## Summary

- hardware: `AMD Ryzen AI MAX+ 395`, `16` logical CPUs, L3 `64 MiB (2 instances)`, profile `evo2-zen5-16c-smt-off`, host `EVO-X2`
- timestamp: `2026-12-28T17:26:01.129259Z`
- colmat (fork, measured) commit: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`, colmat version `0.37.0`, features `std, rayon`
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
Spread guide (computed from this run's own rows): per-engine between-start range median 1.47%, worst 343.87% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 169 of 1020 engine cells exceed 5% and carry `!`; median within-process relative SD 1.12%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
Per-start ratios and every chronological sample are in the run directory named in the provenance section below (`run*.csv`).
How a cell, its `±`/`W` and its `vs` marks are decided, and what they cannot show: [measurement scope](https://github.com/tensor4all/campaign-toolkit/blob/main/docs/measurement-scope.md).
</details>

<details markdown="1">
<summary><code>lu</code>: f64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.60294 ± 0.0103513 (W 0.00758951) | 31.7032 ± 0.984811 (W 0.134892) | - | 🔵 colmat 8.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 5.72852 ± 0.218842 (W 0.0606713) | 18.9551 ± 0.105614 (W 0.177367) | - | 🔵 colmat 3.31× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 8.6219 ± 0.432631 (W 0.24536) | 75.0656 ± 1.20346 (W 1.93674) | - | 🔵 colmat 8.71× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1 [api-inclusive]` | 20.8258 ± 0.214148 (W 0.517832) | 40.4784 ± 0.306727 (W 0.277184) | - | 🔵 colmat 1.94× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.310881 ± 0.00565036 (W 0.00684348) | 0.790565 ± 0.0405962 (W 0.0354386) | - | 🔵 colmat 2.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.481725 ± 0.00341141 (W 0.00295713) | 0.602981 ± 0.0366835 (W 0.0352406) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1` | 0.263701 ± 0.00109647 (W 0.0023365) | 0.836625 ± 0.291437 (W 0.123237) | - | 🔵 colmat 3.17× faster than `faer` (marginal: spread 0.97 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.481715 ± 0.00215347 (W 0.0026618) | 0.562832 ± 0.00868521 (W 0.0269943) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1` | 0.94564 ± 0.00210353 (W 0.00585387) | 3.47838 ± 0.0540161 (W 0.0393911) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 2.06779 ± 0.018637 (W 0.0068147) | 2.90105 ± 0.0285966 (W 0.0751931) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.995659 ± 0.00141176 (W 0.00795749) | 3.54216 ± 0.0194375 (W 0.057019) | - | 🔵 colmat 3.56× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 2.03573 ± 0.0453265 (W 0.0100792) | 2.36768 ± 0.0498866 (W 0.0651515) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: f64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.8146 ± 0.106338 (W 0.0793978) | 46.7968 ± 0.291194 (W 0.946702) | - | 🔵 colmat 3.39× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 17.8078 ± 0.0436234 (W 0.659644) | 46.7904 ± 1.07216 (W 1.7151) | - | 🔵 colmat 2.63× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 32.6105 ± 0.153091 (W 2.17068) | 103.392 ± 1.08607 (W 2.45199) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 45.8245 ± 0.308694 (W 1.19564) | 103.274 ± 2.69999 (W 0.6879) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.835023 ± 0.00370407 (W 0.00310516) | 1.31149 ± 0.00555492 (W 0.00227548) | - | 🔵 colmat 1.57× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.00433 ± 0.00639951 (W 0.0038387) | 1.75799 ± 0.0035041 (W 0.00516148) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.858484 ± 0.00448003 (W 0.00355428) | 1.33135 ± 0.00291483 (W 0.00253693) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.03135 ± 0.000610197 (W 0.00414299) | 1.26802 ± 0.00592356 (W 0.00411608) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.61918 ± 0.00545907 (W 0.00993085) | 7.06029 ± 0.0571379 (W 0.0384723) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.3407 ± 0.0274102 (W 0.011519) | 10.5904 ± 0.0300063 (W 0.173363) | - | 🔵 colmat 2.44× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.6512 ± 0.0139325 (W 0.00664991) | 7.21387 ± 0.029124 (W 0.13634) | - | 🔵 colmat 1.98× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.47692 ± 0.0197789 (W 0.011709) | 6.73262 ± 0.0469289 (W 0.0574838) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: f64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.2902 ± 0.00931533 (W 0.0104592) | 4.16392 ± 0.0439828 (W 0.0960988) | - | 🔵 colmat 3.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 2.35367 ± 0.0480888 (W 0.0248991) | 7.30285 ± 0.157712 (W 0.0836166) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.97831 ± 0.306679 (W 0.0883815) | 7.02735 ± 0.0603279 (W 0.128733) | - | 🔵 colmat 2.36× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 5.65181 ± 0.0748207 (W 0.0374415) | 15.4518 ± 0.0248006 (W 0.0584783) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.099607 ± 0.000871856 (W 0.000687488) | 0.362628 ± 0.00938955 (W 0.0481467) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n255/b1 [api-inclusive]` | 0.118216 ± 0.00037581 (W 0.000554802) | 0.249812 ± 0.0101487 (W 0.0131077) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.091297 ± 0.000536781 (W 0.00084287) | 0.380828 ± 0.033009 (W 0.0289964) | - | 🔵 colmat 4.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.115846 ± 0.00160262 (W 0.000827664) | 0.227233 ± 0.0112153 (W 0.00892966) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.340499 ± 0.00176647 (W 0.00396438) | 1.19318 ± 0.0201042 (W 0.0453886) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1 [api-inclusive]` | 0.467725 ± 0.00150236 (W 0.00274922) | 1.12414 ± 0.0271398 (W 0.0188982) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.326119 ± 0.0013203 (W 0.00286464) | 1.20385 ± 0.0468824 (W 0.0501812) | - | 🔵 colmat 3.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 0.523913 ± 0.0102476 (W 0.00275711) | 1.06122 ± 0.0273431 (W 0.0304607) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: f64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.054749 ± 0.000550999 (W 0.000496417) | 0.060958 ± 0.00715763 (W 0.00175018) | 0.066117 ± 0.000493954 (W 0.000221714) | · | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1536/b1` | 0.103837 ± 0.00133238 (W 0.000563438) | 0.110516 ± 0.00328817 (W 0.00564283) | 0.140526 ± 0.000552247 (W 0.00128359) | 🔵 colmat 1.06× faster than `faer` (marginal: spread 0.96 of the difference) | 🔵 colmat 1.35× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00851 ± 4.04145e-05 (W 9.29102e-05) | 0.00828 ± 6.96443e-05 (W 9.35478e-05) | 0.00544 ± 2.64575e-05 (W 1.61617e-05) | · | 🔴 colmat 1.56× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.00804 ± 3.00056e-05 (W 0.000102514) | 0.007669 ± 2.02567e-05 (W 0.000105623) | 0.00541 ± 5.7735e-06 (W 2.41702e-05) | · | 🔴 colmat 1.49× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.022519 ± 0.000230651 (W 0.000216588) | 0.028439 ± 0.00235154 (W 0.000145327) | 0.01828 ± 0.000144938 (W 0.000130489) | 🔵 colmat 1.26× faster than `faer` (marginal: spread 0.70 of the difference) | 🔴 colmat 1.23× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n513/b1` | 0.021519 ± 0.000960069 (W 0.000207211) | 0.024319 ± 0.000335112 (W 0.00025269) | 0.01897 ± 0.000675552 (W 0.000292507) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.65 of the difference) | 🔴 colmat 1.13× slower than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: f64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 3.00524 ± 0.0322307 (W 0.0094226) | 27.6213 ± 0.140799 (W 0.790207) | - | 🔵 colmat 9.19× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1024/b1 [api-inclusive]` | 5.35124 ± 0.152853 (W 0.0194525) | 18.5096 ± 0.946975 (W 0.153394) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 7.29875 ± 0.133702 (W 0.290572) | 61.3425 ± 0.478273 (W 1.61608) | - | 🔵 colmat 8.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 13.3434 ± 0.135341 (W 0.110088) | 39.3983 ± 0.096873 (W 0.320327) | - | 🔵 colmat 2.95× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.234232 ± 0.000987558 (W 0.00209702) | 0.704887 ± 0.0241913 (W 0.0384205) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.30595 ± 0.00724081 (W 0.00168933) | 0.508814 ± 0.0113584 (W 0.0098719) | - | 🔵 colmat 1.66× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.266472 ± 0.000746749 (W 0.0016767) | 0.729128 ± 0.0196173 (W 0.023527) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1 [api-inclusive]` | 0.485194 ± 0.0062324 (W 0.0420556) | 0.488834 ± 0.0148718 (W 0.0165963) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1` | 0.879692 ± 0.00141489 (W 0.00309719) | 3.20225 ± 0.0431013 (W 0.0582927) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1 [api-inclusive]` | 1.97049 ± 0.0178473 (W 0.00524309) | 2.5693 ± 0.0936286 (W 0.0511476) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 0.9336 ± 0.00333577 (W 0.00426997) | 3.29423 ± 0.0916997 (W 0.386684) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1 [api-inclusive]` | 1.97656 ± 0.0101868 (W 0.00798219) | 2.30752 ± 0.0409731 (W 0.0703312) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: f64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 5.37723 ± 0.00962123 (W 0.0181194) | 62.72 ± 1.07482 (W 1.72123) | - | 🔵 colmat 11.66× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n1536/b1` | 11.4199 ± 0.0394729 (W 0.0383986) | 149.538 ± 0.782297 (W 3.02185) | - | 🔵 colmat 13.09× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.472645 ± 0.00271666 (W 0.0034024) | 2.75597 ± 0.0214638 (W 0.0215437) | - | 🔵 colmat 5.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 0.487395 ± 0.0011724 (W 0.00239438) | 2.91977 ± 0.00861844 (W 0.0203497) | - | 🔵 colmat 5.99× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n511/b1` | 1.54125 ± 0.00616066 (W 0.00618751) | 9.85514 ± 0.0543377 (W 0.09041) | - | 🔵 colmat 6.39× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 1.60366 ± 0.00276381 (W 0.00680653) | 8.56347 ± 0.107797 (W 0.108726) | - | 🔵 colmat 5.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: f64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 8.97528 ± 0.280516 (W 0.0564727) | 75.1788 ± 1.41875 (W 2.65808) | - | 🔵 colmat 8.38× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1024/b1 [api-inclusive]` | 14.9798 ± 0.0966524 (W 0.102522) | 44.908 ± 2.38226 (W 2.70891) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 23.1165 ± 0.44392 (W 1.13225) | 180.637 ± 1.723 (W 1.82731) | - | 🔵 colmat 7.81× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 38.9162 ± 0.163091 (W 0.389636) | 100.272 ± 4.97395 (W 4.25996) | - | 🔵 colmat 2.58× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.63441 ± 0.00237134 (W 0.00476184) | 3.36336 ± 0.157512 (W 0.68259) | - | 🔵 colmat 5.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 1.01518 ± 0.00608049 (W 0.00391464) | 2.68281 ± 0.147896 (W 0.0292114) | - | 🔵 colmat 2.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.655389 ± 0.00212191 (W 0.00339024) | 3.33059 ± 0.0359136 (W 0.0134889) | - | 🔵 colmat 5.08× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 1.03039 ± 0.0105742 (W 0.00357425) | 2.81434 ± 0.181972 (W 0.0393261) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 2.15281 ± 0.00676506 (W 0.00508766) | 12.5836 ± 0.0732642 (W 0.0729709) | - | 🔵 colmat 5.85× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 3.65146 ± 0.00769503 (W 0.0107499) | 9.33804 ± 0.620973 (W 0.0692901) | - | 🔵 colmat 2.56× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 2.20604 ± 0.0393725 (W 0.007752) | 11.0197 ± 0.166631 (W 0.131863) | - | 🔵 colmat 5.00× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1 [api-inclusive]` | 3.7007 ± 0.00143468 (W 0.00613216) | 8.04198 ± 0.114846 (W 0.132362) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: f64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 83.2235 ± 5.31217 (W 1.53477) | 125.559 ± 4.75253 (W 2.2208) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 78.9988 ± 0.803646 (W 1.62171) | 129.525 ± 3.67514 (W 3.89586) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 203.611 ± 1.03524 (W 2.14158) | 293.236 ± 2.33585 (W 1.64245) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 210.187 ± 1.22485 (W 2.2594) | 303.663 ± 1.79229 (W 3.15973) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.97563 ± 0.000905557 (W 0.00984847) | 8.12946 ± 0.107352 (W 0.143325) | - | 🔵 colmat 2.73× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 2.98644 ± 0.00530132 (W 0.004447) | 8.30125 ± 0.101097 (W 0.139335) | - | 🔵 colmat 2.78× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.11893 ± 0.00781798 (W 0.00801732) | 6.54657 ± 0.0166148 (W 0.0259227) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 3.15231 ± 0.0185859 (W 0.00630205) | 6.53531 ± 0.0214507 (W 0.0135953) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 12.8235 ± 0.012111 (W 0.0168298) | 31.7359 ± 0.517757 (W 1.00236) | - | 🔵 colmat 2.47× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 12.8758 ± 0.0417024 (W 0.091314) | 32.0368 ± 0.379627 (W 1.37267) | - | 🔵 colmat 2.49× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 13.2395 ± 0.054309 (W 0.05003) | 22.7228 ± 0.203804 (W 0.518281) | - | 🔵 colmat 1.72× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1 [api-inclusive]` | 13.221 ± 0.0546784 (W 0.0275904) | 23.7234 ± 0.387879 (W 0.924485) | - | 🔵 colmat 1.79× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: f64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 94.3402 ± 0.288068 (W 0.964285) | 171.699 ± 5.81847 (W 1.80387) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 109.952 ± 1.63274 (W 1.28857) | 185.63 ± 1.06609 (W 3.25857) | - | 🔵 colmat 1.69× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 253.533 ± 1.12769 (W 0.961151) | 396.725 ± 1.08543 (W 3.843) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 282.87 ± 1.66073 (W 2.75316) | 421.442 ± 2.98128 (W 5.1187) | - | 🔵 colmat 1.49× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.48761 ± 0.0768247 (W 0.0286148) | 10.6229 ± 0.13512 (W 0.215304) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n255/b1 [api-inclusive]` | 4.50404 ± 0.00746821 (W 0.0117661) | 10.6719 ± 0.265668 (W 0.193943) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.59219 ± 0.00519886 (W 0.00588507) | 8.62278 ± 0.0289405 (W 0.136874) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 4.64923 ± 0.00428864 (W 0.234982) | 8.74128 ± 0.0302183 (W 0.075743) | - | 🔵 colmat 1.88× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.5682 ± 0.0438519 (W 0.0267998) | 41.8512 ± 0.0893277 (W 0.950071) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1 [api-inclusive]` | 17.6173 ± 0.107622 (W 0.530418) | 42.319 ± 0.946893 (W 0.812214) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 17.9262 ± 0.0498436 (W 0.0196453) | 31.334 ± 0.128532 (W 1.01785) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 18.02 ± 0.0714943 (W 0.0192924) | 31.9404 ± 0.490313 (W 1.07713) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: f64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 21.2053 ± 0.0783529 (W 0.11409) | 71.6232 ± 0.499914 (W 0.795695) | - | 🔵 colmat 3.38× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 24.2652 ± 0.117607 (W 0.162971) | 72.8845 ± 0.910306 (W 0.750043) | - | 🔵 colmat 3.00× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 50.787 ± 0.285146 (W 1.83226) | 161.528 ± 0.714491 (W 1.75124) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 58.5128 ± 0.4373 (W 2.65948) | 171.085 ± 0.756825 (W 1.22131) | - | 🔵 colmat 2.92× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.47769 ± 0.00237992 (W 0.00365861) | 5.23962 ± 0.109359 (W 0.224101) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 1.49773 ± 0.0105982 (W 0.00306674) | 5.44514 ± 0.0212309 (W 0.175837) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 1.47722 ± 0.00220239 (W 0.00325536) | 5.23198 ± 0.126696 (W 0.0694387) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 1.49603 ± 0.00571342 (W 0.00331698) | 5.26391 ± 0.019935 (W 0.037679) | - | 🔵 colmat 3.52× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 5.3445 ± 0.00897458 (W 0.0824135) | 18.5091 ± 0.072701 (W 0.182884) | - | 🔵 colmat 3.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 5.37777 ± 0.0096674 (W 0.00602806) | 18.99 ± 0.24855 (W 0.469516) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 5.67847 ± 0.0690175 (W 0.0176678) | 18.5902 ± 0.130452 (W 0.765927) | - | 🔵 colmat 3.27× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 5.67453 ± 0.012579 (W 0.0124791) | 18.7404 ± 0.1014 (W 0.139435) | - | 🔵 colmat 3.30× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details open markdown="1">
<summary><code>lu</code>: f64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 3.09792 ± 0.0142052 (W 0.00792604) | 9.91387 ± 0.520048 (W 0.653129) | 4.27802 ± 0.0197202 (W 0.0536622) | 🔵 colmat 3.20× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n1024/b1 [api-inclusive]` | 7.1687 ± 0.0100585 (W 0.0159016) | 10.2057 ± 0.0792518 (W 0.186261) | - | 🔵 colmat 1.42× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 7.52941 ± 0.600237 (W 0.710624) | 18.3402 ± 0.335673 (W 0.222658) | 11.1418 ± 0.0687334 (W 0.804774) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1536/b1 [api-inclusive]` | 16.9759 ± 0.927996 (W 0.411588) | 22.6391 ± 11.1406 (W 0.894626) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.193454 ± 0.000795005 (W 0.00174547) | 0.449985 ± 0.0228766 (W 0.0187196) | 0.329329 ± 0.00234077 (W 0.00623159) | 🔵 colmat 2.33× faster than `faer` | 🔵 colmat 1.70× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 0.435816 ± 0.00295874 (W 0.00240149) | 0.578602 ± 0.0126772 (W 0.0321247) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.201814 ± 0.00105456 (W 0.00237206) | 0.495544 ± 0.00907238 (W 0.0270008) | 0.348059 ± 0.000860291 (W 0.00480015) | 🔵 colmat 2.46× faster than `faer` | 🔵 colmat 1.72× faster than `lapack-aocl` |  |
| `lu/n257/b1 [api-inclusive]` | 0.432766 ± 0.00072224 (W 0.00199759) | 0.552643 ± 0.0150949 (W 0.0337407) | - | 🔵 colmat 1.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 0.777825 ± 0.00198802 (W 0.0027894) | 2.1488 ± 0.0492225 (W 0.078909) | 1.05093 ± 0.00797938 (W 0.00802648) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 1.35× faster than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 1.81137 ± 0.00934018 (W 0.00440856) | 2.89388 ± 0.0544684 (W 0.0493669) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 0.825893 ± 0.00797818 (W 0.00398661) | 2.1616 ± 0.073521 (W 0.0542287) | 1.07022 ± 0.0553969 (W 0.00903538) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n513/b1 [api-inclusive]` | 1.82546 ± 0.0084919 (W 0.00318923) | 2.38533 ± 0.0454555 (W 0.043565) | - | 🔵 colmat 1.31× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details open markdown="1">
<summary><code>full_piv_lu</code>: f64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 13.3646 ± 0.0515757 (W 0.106802) | 36.8832 ± 1.08026 (W 0.857516) | 2552.26 ± 13.4037 (W 12.5294) | 🔵 colmat 2.76× faster than `faer` | 🔵 colmat 190.97× faster than `lapack-aocl` | `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 16.6061 ± 0.0947424 (W 0.0253965) | 35.9845 ± 0.157544 (W 0.885048) | - | 🔵 colmat 2.17× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 34.4907 ± 0.164799 (W 1.05891) | 84.0118 ± 0.504507 (W 2.16688) | 8964.83 ± 99.7109 (W 13.1488) | 🔵 colmat 2.44× faster than `faer` | 🔵 colmat 259.92× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 40.7028 ± 0.793768 (W 1.28514) | 82.7473 ± 0.276972 (W 2.26935) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 0.768866 ± 0.00436609 (W 0.00164906) | 1.3148 ± 0.00374701 (W 0.00335276) | 9.12104 ± 0.00831418 (W 0.0232976) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 11.86× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 0.939581 ± 0.000916617 (W 0.00194356) | 1.74878 ± 0.00557839 (W 0.006145) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 0.773325 ± 0.000735711 (W 0.00249642) | 1.33088 ± 0.00386909 (W 0.00277935) | 9.3402 ± 0.0101301 (W 0.00744578) | 🔵 colmat 1.72× faster than `faer` | 🔵 colmat 12.08× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 0.963209 ± 0.00039041 (W 0.00349017) | 1.25309 ± 0.000983435 (W 0.00545526) | - | 🔵 colmat 1.30× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 3.43965 ± 0.247373 (W 0.00780575) | 7.10927 ± 0.0763922 (W 0.0540647) | 73.9494 ± 0.102833 (W 0.0324063) | 🔵 colmat 2.07× faster than `faer` | 🔵 colmat 21.50× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n511/b1 [api-inclusive]` | 4.05845 ± 0.0499212 (W 0.00978295) | 10.5941 ± 0.0301918 (W 0.0878867) | - | 🔵 colmat 2.61× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 3.4542 ± 0.0231698 (W 0.0135962) | 7.21497 ± 0.032992 (W 0.167035) | 73.9092 ± 0.0755782 (W 0.0251783) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 21.40× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 4.25073 ± 0.00424888 (W 0.00962589) | 6.60719 ± 0.179398 (W 0.082014) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details open markdown="1">
<summary><code>cholesky</code>: f64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 1.00876 ± 0.00712861 (W 0.00318687) | 2.56462 ± 0.0399756 (W 0.0348727) | 1.08783 ± 0.00613042 (W 0.00576826) | 🔵 colmat 2.54× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` |  |
| `cholesky/n1024/b1 [api-inclusive]` | 1.99962 ± 0.0359444 (W 0.0083918) | 3.36727 ± 0.0417317 (W 0.0439312) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 2.4071 ± 0.00193348 (W 0.00917486) | 4.8005 ± 0.21048 (W 0.620467) | 2.52235 ± 0.0580996 (W 0.0581445) | 🔵 colmat 1.99× faster than `faer` | · | `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 4.72396 ± 0.0744148 (W 0.0143456) | 6.34657 ± 0.0799599 (W 0.0457096) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.089347 ± 0.000348884 (W 0.000423684) | 0.192304 ± 0.00713742 (W 0.00946451) | 0.459305 ± 0.00654084 (W 0.0157908) | 🔵 colmat 2.15× faster than `faer` | 🔵 colmat 5.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.120767 ± 0.000545335 (W 0.00059925) | 0.263001 ± 0.0081994 (W 0.0125463) | - | 🔵 colmat 2.18× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.084137 ± 0.00057709 (W 0.000710961) | 0.187624 ± 0.0128921 (W 0.00750068) | 0.110796 ± 0.00135173 (W 0.0014992) | 🔵 colmat 2.23× faster than `faer` | 🔵 colmat 1.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.116226 ± 0.000321092 (W 0.000564751) | 0.236032 ± 0.00632636 (W 0.00965525) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.30513 ± 0.00229218 (W 0.00285273) | 0.855463 ± 0.0150811 (W 0.0382008) | 0.357159 ± 0.000495715 (W 0.00245385) | 🔵 colmat 2.80× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `cholesky/n511/b1 [api-inclusive]` | 0.467795 ± 0.00305688 (W 0.00229952) | 1.10816 ± 0.0136971 (W 0.01249) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.30262 ± 0.000607215 (W 0.0018696) | 0.870713 ± 0.0151654 (W 0.015436) | 0.373799 ± 0.00117675 (W 0.00211389) | 🔵 colmat 2.88× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` |  |
| `cholesky/n513/b1 [api-inclusive]` | 0.443516 ± 0.00234693 (W 0.00224665) | 1.0369 ± 0.0393062 (W 0.0293525) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details open markdown="1">
<summary><code>triangular_solve</code>: f64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.063198 ± 0.00229594 (W 0.00140322) | 0.073598 ± 0.000755643 (W 0.000710148) | 0.087257 ± 0.00397393 (W 0.000738394) | 🔵 colmat 1.16× faster than `faer` | 🔵 colmat 1.38× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.115676 ± 0.00237905 (W 0.00408903) | 0.122396 ± 0.00647837 (W 0.000746043) | 0.160654 ± 0.00464627 (W 0.00179374) | · | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.00958 ± 8.544e-05 (W 0.000112393) | 0.009609 ± 6.68356e-05 (W 8.70126e-05) | 0.00439 ± 2.08167e-05 (W 3.6169e-05) | · | 🔴 colmat 2.18× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.008629 ± 1.00167e-05 (W 7.86079e-05) | 0.00825 ± 2.51661e-05 (W 5.05984e-05) | 0.00449 ± 5.19615e-06 (W 2.28035e-05) | · | 🔴 colmat 1.92× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.025859 ± 0.000572917 (W 0.000640461) | 0.032569 ± 0.00134318 (W 0.000360689) | 0.019559 ± 0.000450622 (W 0.000263656) | 🔵 colmat 1.26× faster than `faer` | 🔴 colmat 1.32× slower than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.024569 ± 0.000996812 (W 0.000783138) | 0.028559 ± 0.038286 (W 0.00164964) | 0.01801 ± 0.000206786 (W 0.000244416) | · | 🔴 colmat 1.36× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details open markdown="1">
<summary><code>solve</code>: f64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 2.57132 ± 0.00643896 (W 0.00583778) | 8.48795 ± 0.527463 (W 0.158143) | 3.04685 ± 0.153592 (W 0.0457237) | 🔵 colmat 3.30× faster than `faer` | 🔵 colmat 1.18× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 3.80875 ± 0.0243192 (W 0.00956495) | 10.2536 ± 0.62447 (W 0.156849) | - | 🔵 colmat 2.69× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 6.17494 ± 0.188275 (W 0.085628) | 16.9365 ± 0.34846 (W 1.60002) | 6.65614 ± 0.215565 (W 0.128465) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 1.08× faster than `lapack-aocl` (marginal: spread 0.84 of the difference) | `!` between-start range over 5% |
| `solve/n1536/b1 [api-inclusive]` | 9.70905 ± 0.0412431 (W 0.0871434) | 21.3177 ± 0.229211 (W 1.57069) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.194714 ± 0.000695054 (W 0.00161094) | 0.410457 ± 0.002169 (W 0.0163405) | 0.298811 ± 0.00940602 (W 0.00583939) | 🔵 colmat 2.11× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.429937 ± 0.00168501 (W 0.00384229) | 0.501584 ± 0.0132353 (W 0.0190974) | - | 🔵 colmat 1.17× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.198893 ± 0.00106233 (W 0.00107039) | 0.439816 ± 0.00681975 (W 0.0109407) | 0.304361 ± 0.00158039 (W 0.00702393) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 1.53× faster than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.433856 ± 0.00219476 (W 0.00315566) | 0.501475 ± 0.00605807 (W 0.0158541) | - | 🔵 colmat 1.16× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 0.732467 ± 0.000946273 (W 0.00294748) | 1.89038 ± 0.0441725 (W 0.0704353) | 0.883093 ± 0.0284375 (W 0.0135421) | 🔵 colmat 2.58× faster than `faer` | 🔵 colmat 1.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 1.73948 ± 0.00752299 (W 0.00633011) | 2.43616 ± 0.0403431 (W 0.0570715) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1` | 0.748947 ± 0.00517599 (W 0.00381114) | 1.9775 ± 0.0495581 (W 0.0532873) | 0.879282 ± 0.00506269 (W 0.0101965) | 🔵 colmat 2.64× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `solve/n513/b1 [api-inclusive]` | 1.74873 ± 0.00826785 (W 0.0057189) | 2.34152 ± 0.156837 (W 0.0876226) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details open markdown="1">
<summary><code>qr_factor</code>: f64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 4.74977 ± 0.0157599 (W 0.0558862) | 18.802 ± 0.127472 (W 0.288443) | 8.30664 ± 0.00962016 (W 0.0230186) | 🔵 colmat 3.96× faster than `faer` | 🔵 colmat 1.75× faster than `lapack-aocl` |  |
| `qr_factor/n1536/b1` | 10.6637 ± 0.120508 (W 0.547601) | 47.5149 ± 0.784333 (W 2.39508) | 20.4112 ± 0.0624082 (W 0.0339635) | 🔵 colmat 4.46× faster than `faer` | 🔵 colmat 1.91× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.410587 ± 0.00901982 (W 0.00569155) | 2.07393 ± 0.0587751 (W 0.00986643) | 0.509814 ± 0.00530885 (W 0.0120675) | 🔵 colmat 5.05× faster than `faer` | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n257/b1` | 0.422347 ± 0.0020802 (W 0.00346944) | 2.09729 ± 0.0278658 (W 0.024665) | 0.532393 ± 0.00227324 (W 0.00487665) | 🔵 colmat 4.97× faster than `faer` | 🔵 colmat 1.26× faster than `lapack-aocl` |  |
| `qr_factor/n511/b1` | 1.33419 ± 0.0062129 (W 0.00327141) | 5.77118 ± 0.23609 (W 0.0629293) | 1.85351 ± 0.0026401 (W 0.0199713) | 🔵 colmat 4.33× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n513/b1` | 1.38851 ± 0.000346555 (W 0.00257668) | 5.02706 ± 0.0311706 (W 0.141843) | 1.93549 ± 0.0128921 (W 0.0100238) | 🔵 colmat 3.62× faster than `faer` | 🔵 colmat 1.39× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details open markdown="1">
<summary><code>qr</code>: f64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 7.64689 ± 0.106847 (W 0.295046) | 30.9907 ± 0.172152 (W 2.2013) | 46.1439 ± 0.296275 (W 1.11528) | 🔵 colmat 4.05× faster than `faer` | 🔵 colmat 6.03× faster than `lapack-aocl` |  |
| `qr/n1024/b1 [api-inclusive]` | 13.6967 ± 0.125739 (W 0.119372) | 32.6123 ± 0.622912 (W 2.01419) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1` | 18.5763 ± 0.200464 (W 1.29548) | 75.7565 ± 0.170856 (W 2.26927) | 101.977 ± 1.98773 (W 1.33294) | 🔵 colmat 4.08× faster than `faer` | 🔵 colmat 5.49× faster than `lapack-aocl` |  |
| `qr/n1536/b1 [api-inclusive]` | 34.0869 ± 0.264451 (W 0.416158) | 83.9208 ± 3.70106 (W 3.30899) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 0.561343 ± 0.000448007 (W 0.00269156) | 2.58705 ± 0.0169084 (W 0.0249266) | 2.03562 ± 0.0227864 (W 0.0296578) | 🔵 colmat 4.61× faster than `faer` | 🔵 colmat 3.63× faster than `lapack-aocl` |  |
| `qr/n255/b1 [api-inclusive]` | 0.971589 ± 0.00356933 (W 0.00408113) | 2.9258 ± 0.141408 (W 0.0802965) | - | 🔵 colmat 3.01× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 0.571212 ± 0.00390193 (W 0.00307969) | 2.65243 ± 0.0200661 (W 0.0141766) | 2.39953 ± 0.092882 (W 0.531589) | 🔵 colmat 4.64× faster than `faer` | 🔵 colmat 4.20× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n257/b1 [api-inclusive]` | 0.998689 ± 0.00456409 (W 0.00435764) | 3.11237 ± 0.0427117 (W 0.0954501) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 1.85958 ± 0.00887879 (W 0.00354737) | 8.51914 ± 0.260735 (W 1.14969) | 10.8146 ± 0.174256 (W 0.876204) | 🔵 colmat 4.58× faster than `faer` | 🔵 colmat 5.82× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n511/b1 [api-inclusive]` | 3.42998 ± 0.00702627 (W 0.00865656) | 9.98981 ± 0.495834 (W 0.452791) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 1.90708 ± 0.00295533 (W 0.00522855) | 7.67001 ± 0.0883852 (W 0.177451) | 10.9222 ± 0.240931 (W 0.567112) | 🔵 colmat 4.02× faster than `faer` | 🔵 colmat 5.73× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 3.50318 ± 0.0175186 (W 0.0118579) | 8.1268 ± 0.0108979 (W 0.286717) | - | 🔵 colmat 2.32× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details open markdown="1">
<summary><code>svd_values</code>: f64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 68.2777 ± 0.338233 (W 0.851689) | 120.686 ± 8.51014 (W 2.91887) | 177.992 ± 9.12921 (W 2.9711) | 🔵 colmat 1.77× faster than `faer` | 🔵 colmat 2.61× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 67.2628 ± 0.764801 (W 0.828299) | 118.111 ± 1.06567 (W 2.29151) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 185.864 ± 1.60658 (W 2.54356) | 273.739 ± 1.42748 (W 11.9984) | 341.885 ± 3.41855 (W 3.82678) | 🔵 colmat 1.47× faster than `faer` | 🔵 colmat 1.84× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 188.398 ± 0.199004 (W 2.12286) | 281.842 ± 3.85211 (W 2.64268) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 2.97393 ± 0.00331911 (W 0.00390177) | 8.09459 ± 0.0212905 (W 0.0967676) | 3.35966 ± 0.0430343 (W 0.00524812) | 🔵 colmat 2.72× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` |  |
| `svd_values/n255/b1 [api-inclusive]` | 2.97268 ± 0.0166615 (W 0.00736922) | 8.14806 ± 0.100181 (W 0.0945083) | - | 🔵 colmat 2.74× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 3.12269 ± 0.00285711 (W 0.00807242) | 6.53866 ± 0.0171605 (W 0.0131512) | 3.48074 ± 0.0258051 (W 0.00731996) | 🔵 colmat 2.09× faster than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `svd_values/n257/b1 [api-inclusive]` | 3.1247 ± 0.00404954 (W 0.0106003) | 6.58105 ± 0.0371175 (W 0.0837882) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 12.825 ± 0.114556 (W 0.0405859) | 31.3885 ± 0.22195 (W 0.271829) | 21.4484 ± 0.105496 (W 0.025707) | 🔵 colmat 2.45× faster than `faer` | 🔵 colmat 1.67× faster than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 12.7743 ± 0.0611863 (W 0.0174219) | 32.2693 ± 0.207382 (W 1.78156) | - | 🔵 colmat 2.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 13.2258 ± 0.0203051 (W 0.0187217) | 22.652 ± 0.768971 (W 0.0983889) | 21.4553 ± 0.146133 (W 0.018694) | 🔵 colmat 1.71× faster than `faer` | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_values/n513/b1 [api-inclusive]` | 13.2077 ± 0.0159918 (W 0.292314) | 23.3772 ± 0.360352 (W 1.04424) | - | 🔵 colmat 1.77× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details open markdown="1">
<summary><code>svd_thin</code>: f64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 87.9624 ± 0.21943 (W 1.39077) | 162.081 ± 1.32741 (W 1.96169) | 267.306 ± 4.21125 (W 2.06263) | 🔵 colmat 1.84× faster than `faer` | 🔵 colmat 3.04× faster than `lapack-aocl` |  |
| `svd_thin/n1024/b1 [api-inclusive]` | 100.343 ± 0.870171 (W 1.48196) | 175.361 ± 2.3104 (W 3.90328) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 236.63 ± 2.86965 (W 1.40869) | 378.592 ± 1.56689 (W 2.83672) | 578.212 ± 2.04645 (W 6.17947) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 2.44× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 264.031 ± 1.19719 (W 2.41586) | 408.968 ± 4.66006 (W 29.2942) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 4.47042 ± 0.102399 (W 0.159648) | 10.6885 ± 0.209957 (W 0.461577) | 7.18612 ± 0.009168 (W 0.0449905) | 🔵 colmat 2.39× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 4.47853 ± 0.00819182 (W 0.00762817) | 10.9917 ± 0.271219 (W 0.105685) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 4.60175 ± 0.00300482 (W 0.00498292) | 8.66904 ± 0.0213607 (W 0.0625649) | 7.42594 ± 0.0157777 (W 0.0474489) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 1.61× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 4.63049 ± 0.0048355 (W 0.0109297) | 8.77017 ± 0.067032 (W 0.0973612) | - | 🔵 colmat 1.89× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 17.5762 ± 0.0184449 (W 0.135035) | 41.6409 ± 0.0367348 (W 0.763933) | 33.8084 ± 0.357606 (W 0.119113) | 🔵 colmat 2.37× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 17.6371 ± 0.235207 (W 0.134708) | 42.3831 ± 1.21396 (W 1.00682) | - | 🔵 colmat 2.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n513/b1` | 17.9558 ± 0.187269 (W 0.0572932) | 31.1398 ± 0.046185 (W 0.95078) | 34.4105 ± 0.282324 (W 0.0690275) | 🔵 colmat 1.73× faster than `faer` | 🔵 colmat 1.92× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 18.0096 ± 0.0298349 (W 0.303475) | 31.4517 ± 0.339642 (W 0.986775) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details open markdown="1">
<summary><code>eigh</code>: f64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 19.7849 ± 0.120083 (W 0.0833046) | 69.0099 ± 1.13934 (W 0.831936) | 108.403 ± 1.13946 (W 2.09792) | 🔵 colmat 3.49× faster than `faer` | 🔵 colmat 5.48× faster than `lapack-aocl` |  |
| `eigh/n1024/b1 [api-inclusive]` | 23.9376 ± 0.0328691 (W 0.542732) | 70.1657 ± 0.528393 (W 0.807683) | - | 🔵 colmat 2.93× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 47.73 ± 0.272373 (W 1.85829) | 152.488 ± 2.01074 (W 1.87898) | 274.292 ± 5.33166 (W 7.36304) | 🔵 colmat 3.19× faster than `faer` | 🔵 colmat 5.75× faster than `lapack-aocl` |  |
| `eigh/n1536/b1 [api-inclusive]` | 57.9258 ± 0.365499 (W 1.58603) | 163.174 ± 0.816849 (W 1.83111) | - | 🔵 colmat 2.82× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 1.4835 ± 0.0043293 (W 0.00160273) | 5.39692 ± 0.154933 (W 0.206077) | 5.0548 ± 0.00726881 (W 0.016774) | 🔵 colmat 3.64× faster than `faer` | 🔵 colmat 3.41× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n255/b1 [api-inclusive]` | 1.48291 ± 0.00984403 (W 0.00540986) | 5.25522 ± 0.182487 (W 0.133586) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n257/b1` | 1.48578 ± 0.00840046 (W 0.00487854) | 5.23227 ± 0.032588 (W 0.0759203) | 5.31786 ± 0.0122985 (W 0.0219735) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 3.58× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 1.49655 ± 0.00166191 (W 0.00882045) | 5.28443 ± 0.0200455 (W 0.0576908) | - | 🔵 colmat 3.53× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 5.33271 ± 0.0141151 (W 0.0223678) | 18.7371 ± 0.148763 (W 0.209527) | 24.141 ± 0.0816636 (W 1.1255) | 🔵 colmat 3.51× faster than `faer` | 🔵 colmat 4.53× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 5.36516 ± 0.00650969 (W 0.0120039) | 18.9728 ± 0.211462 (W 0.0936884) | - | 🔵 colmat 3.54× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 5.30056 ± 0.0152775 (W 0.00714513) | 18.6434 ± 0.224868 (W 0.81408) | 24.0921 ± 0.0626651 (W 1.08458) | 🔵 colmat 3.52× faster than `faer` | 🔵 colmat 4.55× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 5.35301 ± 0.0333599 (W 0.0108284) | 18.7583 ± 0.0374348 (W 0.320952) | - | 🔵 colmat 3.50× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, c order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.84044 ± 0.00304714 (W 0.0349337) | 35.9567 ± 0.0872729 (W 0.823646) | - | 🔵 colmat 4.59× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1024/b1 [api-inclusive]` | 17.9365 ± 0.222171 (W 0.265757) | 23.7884 ± 1.84522 (W 0.438277) | - | 🔵 colmat 1.33× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1536/b1` | 24.1758 ± 0.309571 (W 0.915958) | 78.7521 ± 0.151222 (W 2.00932) | - | 🔵 colmat 3.26× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n1536/b1 [api-inclusive]` | 40.3162 ± 0.653509 (W 1.19937) | 70.5935 ± 5.55544 (W 1.18638) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.600001 ± 0.00653554 (W 0.00822485) | 0.97117 ± 0.029589 (W 0.0308092) | - | 🔵 colmat 1.62× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n255/b1 [api-inclusive]` | 1.03843 ± 0.0116403 (W 0.0044738) | 1.04822 ± 0.0256249 (W 0.0274376) | - | · | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.551063 ± 0.00181525 (W 0.00203578) | 0.990429 ± 0.0444972 (W 0.0432656) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 1.02098 ± 0.00321719 (W 0.00253888) | 0.920311 ± 0.0295017 (W 0.0357102) | - | 🔴 colmat 1.11× slower than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n511/b1` | 2.08191 ± 0.0562284 (W 0.00727537) | 4.17574 ± 0.104923 (W 0.120843) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n511/b1 [api-inclusive]` | 3.96836 ± 0.103979 (W 0.278806) | 4.11027 ± 0.0746902 (W 0.083152) | - | · | - | `*` one row has no measurement here |
| `lu/n513/b1` | 2.15143 ± 0.00755693 (W 0.00645475) | 4.27079 ± 0.0797054 (W 0.0758927) | - | 🔵 colmat 1.99× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1 [api-inclusive]` | 3.95607 ± 0.00991978 (W 0.00777599) | 3.94723 ± 0.0412624 (W 0.0978013) | - | · | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, c order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 25.2207 ± 0.285355 (W 1.38309) | 68.0125 ± 6.48447 (W 2.13806) | - | 🔵 colmat 2.70× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 33.4159 ± 0.0399012 (W 1.48776) | 90.9179 ± 38.6584 (W 1.17994) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n1536/b1` | 70.3813 ± 0.0975924 (W 3.2822) | 136.029 ± 1.91769 (W 2.4934) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 82.3795 ± 0.849933 (W 1.73592) | 161.391 ± 3.2796 (W 2.67706) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.19389 ± 0.0028059 (W 0.00213892) | 2.83811 ± 0.00422123 (W 0.00367134) | - | 🔵 colmat 2.38× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.52074 ± 0.00562964 (W 0.0031266) | 3.87801 ± 0.0291378 (W 0.00807005) | - | 🔵 colmat 2.55× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.23911 ± 0.0549396 (W 0.00556264) | 2.89903 ± 0.0148146 (W 0.0058785) | - | 🔵 colmat 2.34× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.58617 ± 0.013521 (W 0.00397576) | 2.93639 ± 0.0374179 (W 0.00931128) | - | 🔵 colmat 1.85× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.94961 ± 0.0524919 (W 0.118572) | 12.2403 ± 0.0309514 (W 0.0450443) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1 [api-inclusive]` | 7.41859 ± 0.150236 (W 0.351278) | 15.9969 ± 0.055403 (W 0.245948) | - | 🔵 colmat 2.16× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 6.08784 ± 0.0900773 (W 0.00474286) | 12.5352 ± 0.0473378 (W 0.152305) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.49192 ± 0.0309913 (W 0.015071) | 12.0405 ± 0.0359845 (W 0.0530227) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, c order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 3.04952 ± 0.0331972 (W 0.00911464) | 6.22174 ± 0.0590345 (W 0.164914) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1024/b1 [api-inclusive]` | 4.96544 ± 0.0293169 (W 0.0538058) | 9.02444 ± 0.138644 (W 0.204984) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 7.41695 ± 0.267098 (W 0.0503204) | 13.053 ± 0.125821 (W 0.181059) | - | 🔵 colmat 1.76× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 20.0154 ± 0.185845 (W 0.113276) | 34.8853 ± 0.596015 (W 1.10584) | - | 🔵 colmat 1.74× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.246042 ± 0.0013996 (W 0.000459069) | 0.763627 ± 0.0819809 (W 0.130878) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.299711 ± 0.00861018 (W 0.00219415) | 0.489885 ± 0.0214664 (W 0.014552) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n257/b1` | 0.229003 ± 0.000672409 (W 0.000874157) | 0.823904 ± 0.00944243 (W 0.0125023) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1 [api-inclusive]` | 0.285591 ± 0.00455978 (W 0.00105609) | 0.457936 ± 0.0154405 (W 0.0143127) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1` | 0.760966 ± 0.00396373 (W 0.00281599) | 2.21536 ± 0.0700743 (W 0.0931895) | - | 🔵 colmat 2.91× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.17965 ± 0.00759704 (W 0.00503264) | 1.73716 ± 0.0233194 (W 0.0245741) | - | 🔵 colmat 1.47× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.727886 ± 0.00244742 (W 0.00252159) | 2.28474 ± 0.0199717 (W 0.0699579) | - | 🔵 colmat 3.14× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1 [api-inclusive]` | 1.26567 ± 0.00984277 (W 0.0323227) | 1.61029 ± 0.013144 (W 0.0491196) | - | 🔵 colmat 1.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, c order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.105727 ± 0.00563466 (W 0.000744511) | 0.110457 ± 0.00475057 (W 0.00672253) | 0.160925 ± 0.00192518 (W 0.00149838) | · | 🔵 colmat 1.52× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n1536/b1` | 0.154745 ± 0.00777409 (W 0.00183529) | 0.207963 ± 0.0055169 (W 0.0018249) | 0.366208 ± 0.013559 (W 0.00419824) | 🔵 colmat 1.34× faster than `faer` | 🔵 colmat 2.37× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.014619 ± 0.000137588 (W 0.000149994) | 0.01561 ± 0.000141599 (W 7.43256e-05) | 0.01258 ± 8.17945e-05 (W 7.4775e-05) | 🔵 colmat 1.07× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.014269 ± 9.09414e-05 (W 4.24299e-05) | 0.01548 ± 6.61085e-05 (W 6.29865e-05) | 0.0123 ± 4e-05 (W 5.34256e-05) | 🔵 colmat 1.08× faster than `faer` | 🔴 colmat 1.16× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.037769 ± 0.00117984 (W 0.00014955) | 0.059648 ± 0.000891996 (W 0.000313232) | 0.042418 ± 0.000280084 (W 0.000199375) | 🔵 colmat 1.58× faster than `faer` | 🔵 colmat 1.12× faster than `lapack-aocl` | `!` between-start range over 5% |
| `triangular_solve/n513/b1` | 0.034609 ± 0.000956574 (W 0.000149289) | 0.042888 ± 0.00190579 (W 0.000692971) | 0.045378 ± 0.000791193 (W 0.000252969) | 🔵 colmat 1.24× faster than `faer` | 🔵 colmat 1.31× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, c order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 7.29742 ± 0.0779703 (W 0.0892846) | 32.7531 ± 1.78783 (W 0.376233) | - | 🔵 colmat 4.49× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 12.1416 ± 0.0831559 (W 0.077505) | 24.069 ± 47.5498 (W 0.754753) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n1536/b1` | 22.9279 ± 0.21745 (W 1.1934) | 71.5679 ± 0.319126 (W 1.26788) | - | 🔵 colmat 3.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1 [api-inclusive]` | 40.3292 ± 0.394397 (W 0.344393) | 75.0054 ± 4.11941 (W 0.756849) | - | 🔵 colmat 1.86× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.477725 ± 0.00124243 (W 0.00481537) | 0.913811 ± 0.0179 (W 0.0406437) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n255/b1 [api-inclusive]` | 1.01571 ± 0.00150171 (W 0.00360952) | 0.867143 ± 0.0096813 (W 0.0315141) | - | 🔴 colmat 1.17× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n257/b1` | 0.538323 ± 0.00206887 (W 0.00214659) | 0.939941 ± 0.0444804 (W 0.043351) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1 [api-inclusive]` | 1.00873 ± 0.00170666 (W 0.00201456) | 0.887002 ± 0.0106317 (W 0.0323404) | - | 🔴 colmat 1.14× slower than `faer` | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.7286 ± 0.0409374 (W 0.00995277) | 3.9839 ± 0.281204 (W 0.0703822) | - | 🔵 colmat 2.30× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.64745 ± 0.0138177 (W 0.00995748) | 3.69326 ± 0.080209 (W 0.0573858) | - | · | - | `*` one row has no measurement here |
| `solve/n513/b1` | 1.89134 ± 0.0315921 (W 0.0387581) | 4.01276 ± 0.0356054 (W 0.0849198) | - | 🔵 colmat 2.12× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n513/b1 [api-inclusive]` | 3.74026 ± 0.00684722 (W 0.00636388) | 5.39526 ± 0.158737 (W 0.0484649) | - | 🔵 colmat 1.44× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, c order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.9838 ± 0.305085 (W 0.130752) | 70.4972 ± 0.858782 (W 2.39915) | - | 🔵 colmat 6.42× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 31.0263 ± 0.119978 (W 1.63497) | 163.638 ± 2.20872 (W 2.79137) | - | 🔵 colmat 5.27× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 1.01573 ± 0.00676108 (W 0.00250387) | 3.34376 ± 0.0385321 (W 0.0418947) | - | 🔵 colmat 3.29× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n257/b1` | 1.03413 ± 0.080539 (W 0.00291916) | 3.38793 ± 0.279014 (W 0.0434973) | - | 🔵 colmat 3.28× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n511/b1` | 3.10377 ± 0.0116539 (W 0.00895114) | 11.8606 ± 0.270428 (W 0.183262) | - | 🔵 colmat 3.82× faster than `faer` | - | `*` one row has no measurement here |
| `qr_factor/n513/b1` | 3.10204 ± 0.00918252 (W 0.00463535) | 11.734 ± 0.253931 (W 0.192735) | - | 🔵 colmat 3.78× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, c order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 20.1159 ± 0.0434363 (W 1.32535) | 95.5149 ± 1.6292 (W 2.19866) | - | 🔵 colmat 4.75× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1024/b1 [api-inclusive]` | 35.0704 ± 0.2295 (W 0.749707) | 73.5049 ± 4.18173 (W 2.35827) | - | 🔵 colmat 2.10× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 57.979 ± 0.129981 (W 2.09512) | 222.247 ± 2.50102 (W 1.14472) | - | 🔵 colmat 3.83× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n1536/b1 [api-inclusive]` | 82.8913 ± 0.393536 (W 0.8145) | 183.949 ± 0.758158 (W 2.39554) | - | 🔵 colmat 2.22× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.37048 ± 0.002486 (W 0.00182496) | 4.1871 ± 0.248806 (W 0.0596808) | - | 🔵 colmat 3.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n255/b1 [api-inclusive]` | 2.10368 ± 0.0194587 (W 0.0113395) | 4.29894 ± 0.308317 (W 0.0535378) | - | 🔵 colmat 2.04× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 1.3954 ± 0.0020875 (W 0.00374323) | 4.42007 ± 0.0695172 (W 0.0547588) | - | 🔵 colmat 3.17× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n257/b1 [api-inclusive]` | 2.12347 ± 0.117053 (W 0.00423832) | 4.36952 ± 0.00621715 (W 0.0877189) | - | 🔵 colmat 2.06× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n511/b1` | 4.59302 ± 0.0341748 (W 0.0791878) | 16.7288 ± 0.115409 (W 0.963541) | - | 🔵 colmat 3.64× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1 [api-inclusive]` | 7.39717 ± 0.00761275 (W 0.0339821) | 14.1196 ± 0.220895 (W 0.231135) | - | 🔵 colmat 1.91× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n513/b1` | 4.57292 ± 0.361574 (W 0.582012) | 17.0539 ± 0.126476 (W 0.17111) | - | 🔵 colmat 3.73× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1 [api-inclusive]` | 7.4549 ± 0.303458 (W 0.0370828) | 13.7153 ± 1.33351 (W 0.905641) | - | 🔵 colmat 1.84× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, c order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 155.044 ± 27.2249 (W 7.65807) | 187.939 ± 36.1699 (W 2.81885) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1024/b1 [api-inclusive]` | 126.318 ± 32.1656 (W 1.36296) | 166.735 ± 13.6025 (W 2.94598) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1536/b1` | 355.663 ± 6.13303 (W 3.05175) | 388.856 ± 4.29218 (W 1.7774) | - | 🔵 colmat 1.09× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1 [api-inclusive]` | 355.532 ± 2.23829 (W 3.72802) | 402.498 ± 12.9853 (W 4.00255) | - | 🔵 colmat 1.13× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.27293 ± 0.0471734 (W 0.0147785) | 12.5127 ± 0.0983578 (W 0.020586) | - | 🔵 colmat 2.37× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n255/b1 [api-inclusive]` | 5.25583 ± 0.00450935 (W 0.0114712) | 12.8993 ± 0.023528 (W 0.154688) | - | 🔵 colmat 2.45× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.38049 ± 0.0105992 (W 0.0101021) | 10.4684 ± 0.0296243 (W 0.100748) | - | 🔵 colmat 1.95× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1 [api-inclusive]` | 5.39001 ± 0.0598053 (W 0.0157962) | 10.3995 ± 0.0290673 (W 0.023337) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 25.9313 ± 0.0786869 (W 0.43873) | 38.7825 ± 0.357192 (W 0.229724) | - | 🔵 colmat 1.50× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1 [api-inclusive]` | 25.8763 ± 0.0358299 (W 0.110061) | 40.0509 ± 0.271521 (W 0.345766) | - | 🔵 colmat 1.55× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 26.3658 ± 0.0416905 (W 0.418986) | 31.2779 ± 0.835989 (W 0.209979) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n513/b1 [api-inclusive]` | 26.4313 ± 0.0728565 (W 0.573814) | 31.9094 ± 0.570687 (W 1.05171) | - | 🔵 colmat 1.21× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, c order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 163.839 ± 2.96396 (W 2.60085) | 228.058 ± 6.78402 (W 1.14012) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 190.64 ± 1.07173 (W 1.62699) | 266.217 ± 9.44664 (W 4.37718) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1536/b1` | 441.01 ± 4.45504 (W 2.49294) | 545.048 ± 4.79775 (W 6.52482) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1 [api-inclusive]` | 495.119 ± 3.52097 (W 2.43913) | 611.096 ± 11.8538 (W 32.4418) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.41545 ± 6.82468 (W 0.64228) | 16.2966 ± 0.075117 (W 0.318818) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n255/b1 [api-inclusive]` | 7.39062 ± 0.0209665 (W 0.0153991) | 16.6653 ± 0.0478411 (W 0.299004) | - | 🔵 colmat 2.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.5297 ± 0.0708402 (W 0.0186874) | 13.6291 ± 0.112517 (W 0.342918) | - | 🔵 colmat 1.81× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1 [api-inclusive]` | 7.55006 ± 0.0155515 (W 0.010482) | 13.7735 ± 0.130573 (W 0.403089) | - | 🔵 colmat 1.82× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 33.62 ± 0.151959 (W 0.962711) | 54.6338 ± 1.48873 (W 0.377859) | - | 🔵 colmat 1.63× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n511/b1 [api-inclusive]` | 33.8299 ± 0.0982998 (W 0.601415) | 54.4805 ± 0.766726 (W 1.31718) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 34.0676 ± 0.0245709 (W 0.305534) | 45.5677 ± 0.230688 (W 0.948527) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1 [api-inclusive]` | 34.1797 ± 0.134213 (W 0.972833) | 46.2699 ± 0.221577 (W 0.803746) | - | 🔵 colmat 1.35× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, c order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 39.5114 ± 0.165356 (W 2.03548) | 105.05 ± 0.531693 (W 1.47604) | - | 🔵 colmat 2.66× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1024/b1 [api-inclusive]` | 45.3653 ± 0.723586 (W 1.06712) | 111.628 ± 0.680183 (W 0.941546) | - | 🔵 colmat 2.46× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 109.995 ± 0.65614 (W 2.59905) | 241.935 ± 2.88135 (W 3.14625) | - | 🔵 colmat 2.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1 [api-inclusive]` | 129.932 ± 1.18025 (W 1.79055) | 263.641 ± 0.818111 (W 3.21146) | - | 🔵 colmat 2.03× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.11189 ± 0.00415351 (W 0.00542751) | 7.5789 ± 0.0204388 (W 0.156986) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n255/b1 [api-inclusive]` | 2.14285 ± 0.00377816 (W 0.00359024) | 7.59764 ± 0.0450734 (W 0.103587) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.09805 ± 0.0131119 (W 0.0092104) | 7.7197 ± 0.0738522 (W 0.0939207) | - | 🔵 colmat 3.68× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1 [api-inclusive]` | 2.13039 ± 0.0120995 (W 0.00409469) | 7.66629 ± 0.0476834 (W 0.0566155) | - | 🔵 colmat 3.60× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.57871 ± 0.00902584 (W 0.0220325) | 26.5543 ± 0.0561907 (W 0.138507) | - | 🔵 colmat 3.10× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1 [api-inclusive]` | 8.63929 ± 0.0110687 (W 0.0187532) | 26.6982 ± 0.191877 (W 0.186887) | - | 🔵 colmat 3.09× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.7149 ± 0.0384056 (W 0.0209358) | 26.7594 ± 0.0956685 (W 0.170525) | - | 🔵 colmat 3.07× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1 [api-inclusive]` | 8.7836 ± 0.0221526 (W 0.0940374) | 27.0574 ± 0.120095 (W 0.36186) | - | 🔵 colmat 3.08× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>lu</code>: c64, f order</summary>

### lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n1024/b1` | 7.29832 ± 0.0116097 (W 0.0170977) | 13.0901 ± 0.16758 (W 0.189407) | 8.421 ± 0.0778501 (W 0.097152) | 🔵 colmat 1.79× faster than `faer` | 🔵 colmat 1.15× faster than `lapack-aocl` |  |
| `lu/n1024/b1 [api-inclusive]` | 16.0478 ± 0.141262 (W 0.314558) | 15.7053 ± 0.0836709 (W 0.256415) | - | · | - | `*` one row has no measurement here |
| `lu/n1536/b1` | 17.9143 ± 0.356472 (W 0.914717) | 28.9432 ± 0.0843192 (W 0.913697) | 18.9469 ± 0.095381 (W 0.511249) | 🔵 colmat 1.62× faster than `faer` | 🔵 colmat 1.06× faster than `lapack-aocl` (marginal: spread 0.89 of the difference) |  |
| `lu/n1536/b1 [api-inclusive]` | 36.8196 ± 0.0957555 (W 1.15012) | 51.2756 ± 0.316968 (W 1.04424) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/1024`, `lu/1536`.

### lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `lu/n255/b1` | 0.440696 ± 0.00317286 (W 0.00280144) | 0.818944 ± 0.0132574 (W 0.0300673) | 0.287371 ± 0.000304357 (W 0.00138926) | 🔵 colmat 1.86× faster than `faer` | 🔴 colmat 1.53× slower than `lapack-aocl` |  |
| `lu/n255/b1 [api-inclusive]` | 0.96537 ± 0.0074968 (W 0.00381029) | 1.04414 ± 0.0162369 (W 0.0365978) | - | 🔵 colmat 1.08× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n257/b1` | 0.472255 ± 0.0121544 (W 0.00234493) | 0.772576 ± 0.0269029 (W 0.0421911) | 0.30653 ± 0.00373124 (W 0.00248114) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.54× slower than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n257/b1 [api-inclusive]` | 0.967641 ± 0.0055046 (W 0.00513688) | 0.893622 ± 0.00547686 (W 0.0481819) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.65 of the difference) | - | `*` one row has no measurement here |
| `lu/n511/b1` | 1.76668 ± 0.0440371 (W 0.0072533) | 3.3552 ± 0.0563612 (W 0.0769199) | 1.07418 ± 0.0118451 (W 0.00469518) | 🔵 colmat 1.90× faster than `faer` | 🔴 colmat 1.64× slower than `lapack-aocl` |  |
| `lu/n511/b1 [api-inclusive]` | 3.7161 ± 0.0304823 (W 0.0187903) | 4.4402 ± 0.109448 (W 0.144478) | - | 🔵 colmat 1.19× faster than `faer` | - | `*` one row has no measurement here |
| `lu/n513/b1` | 1.80964 ± 0.00536492 (W 0.00670799) | 3.43568 ± 0.00703785 (W 0.0601254) | 1.81343 ± 0.0146392 (W 0.0214608) | 🔵 colmat 1.90× faster than `faer` | · |  |
| `lu/n513/b1 [api-inclusive]` | 3.64284 ± 0.0174876 (W 0.00621155) | 3.93943 ± 0.0904679 (W 0.081063) | - | 🔵 colmat 1.08× faster than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `lu/255`, `lu/257`, `lu/511`, `lu/513`.

</details>

<details markdown="1">
<summary><code>full_piv_lu</code>: c64, f order</summary>

### full_piv_lu, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n1024/b1` | 24.3515 ± 0.125999 (W 1.88436) | 51.5826 ± 0.997499 (W 1.0637) | 7627.17 ± 24.917 (W 3.78781) | 🔵 colmat 2.12× faster than `faer` | 🔵 colmat 313.21× faster than `lapack-aocl` |  |
| `full_piv_lu/n1024/b1 [api-inclusive]` | 30.9922 ± 0.146158 (W 1.29645) | 51.1403 ± 0.822957 (W 1.60444) | - | 🔵 colmat 1.65× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n1536/b1` | 64.8236 ± 1.31589 (W 1.81132) | 119.737 ± 1.36455 (W 2.70989) | 25896.7 ± 86.1643 (W 13.6882) | 🔵 colmat 1.85× faster than `faer` | 🔵 colmat 399.49× faster than `lapack-aocl` |  |
| `full_piv_lu/n1536/b1 [api-inclusive]` | 78.3918 ± 0.314403 (W 1.16443) | 137.262 ± 1.51511 (W 2.69113) | - | 🔵 colmat 1.75× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/1024`, `full_piv_lu/1536`.

### full_piv_lu, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/n255/b1` | 1.06567 ± 0.00111792 (W 0.010234) | 2.84519 ± 0.01661 (W 0.00273443) | 115.475 ± 0.387233 (W 0.0405) | 🔵 colmat 2.67× faster than `faer` | 🔵 colmat 108.36× faster than `lapack-aocl` |  |
| `full_piv_lu/n255/b1 [api-inclusive]` | 1.43833 ± 0.00951899 (W 0.0043486) | 3.83781 ± 0.036013 (W 0.00587651) | - | 🔵 colmat 2.67× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n257/b1` | 1.10786 ± 0.00987608 (W 0.00403376) | 2.9074 ± 0.0142906 (W 0.00470378) | 118.251 ± 0.435684 (W 0.023235) | 🔵 colmat 2.62× faster than `faer` | 🔵 colmat 106.74× faster than `lapack-aocl` |  |
| `full_piv_lu/n257/b1 [api-inclusive]` | 1.51007 ± 0.0120707 (W 0.0037843) | 2.89305 ± 0.00778829 (W 0.00596529) | - | 🔵 colmat 1.92× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n511/b1` | 5.53206 ± 0.0281901 (W 0.0149592) | 12.2376 ± 0.214722 (W 0.0998471) | 927.848 ± 3.92862 (W 0.566781) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 167.72× faster than `lapack-aocl` |  |
| `full_piv_lu/n511/b1 [api-inclusive]` | 6.94871 ± 0.0886287 (W 0.00951448) | 15.8911 ± 0.156608 (W 0.142705) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here |
| `full_piv_lu/n513/b1` | 5.67168 ± 0.0102007 (W 0.0947634) | 12.5557 ± 0.1344 (W 0.263333) | 935.77 ± 3.14347 (W 0.419449) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 164.99× faster than `lapack-aocl` |  |
| `full_piv_lu/n513/b1 [api-inclusive]` | 7.22031 ± 0.0923684 (W 0.0774609) | 12.1184 ± 0.0941947 (W 0.0994547) | - | 🔵 colmat 1.68× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/255`, `full_piv_lu/257`, `full_piv_lu/511`, `full_piv_lu/513`.

</details>

<details markdown="1">
<summary><code>cholesky</code>: c64, f order</summary>

### cholesky, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n1024/b1` | 2.68795 ± 0.0586742 (W 0.532471) | 4.13722 ± 0.151202 (W 0.483179) | 8.92007 ± 0.113741 (W 0.885441) | 🔵 colmat 1.54× faster than `faer` | 🔵 colmat 3.32× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n1024/b1 [api-inclusive]` | 4.31131 ± 0.0701198 (W 0.00802122) | 5.29838 ± 0.143955 (W 0.0827694) | - | 🔵 colmat 1.23× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n1536/b1` | 6.87635 ± 0.433618 (W 0.0208127) | 8.89619 ± 0.53244 (W 0.101195) | 15.9524 ± 0.393774 (W 1.31862) | 🔵 colmat 1.29× faster than `faer` | 🔵 colmat 2.32× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1536/b1 [api-inclusive]` | 18.0088 ± 0.305998 (W 0.327004) | 22.6332 ± 0.23429 (W 0.422394) | - | 🔵 colmat 1.26× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024`, `cholesky/1536`.

### cholesky, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n255/b1` | 0.235373 ± 0.00212653 (W 0.00126336) | 0.375669 ± 0.0105414 (W 0.0167625) | 1.87241 ± 0.291955 (W 0.688712) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 7.96× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n255/b1 [api-inclusive]` | 0.30039 ± 0.00141915 (W 0.0015629) | 0.482425 ± 0.00783416 (W 0.0154164) | - | 🔵 colmat 1.61× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n257/b1` | 0.224673 ± 0.00128371 (W 0.00118603) | 0.376138 ± 0.0129554 (W 0.00826502) | 2.06814 ± 0.0295961 (W 0.0469345) | 🔵 colmat 1.67× faster than `faer` | 🔵 colmat 9.21× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n257/b1 [api-inclusive]` | 0.286712 ± 0.0022534 (W 0.00186054) | 0.457885 ± 0.00808773 (W 0.0160505) | - | 🔵 colmat 1.60× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n511/b1` | 0.744147 ± 0.00514043 (W 0.00346645) | 1.39743 ± 0.12721 (W 0.0416714) | 3.98835 ± 0.275893 (W 0.657615) | 🔵 colmat 1.88× faster than `faer` | 🔵 colmat 5.36× faster than `lapack-aocl` | `!` between-start range over 5% |
| `cholesky/n511/b1 [api-inclusive]` | 1.05397 ± 0.00642882 (W 0.0063714) | 1.76181 ± 0.0146956 (W 0.0243692) | - | 🔵 colmat 1.67× faster than `faer` | - | `*` one row has no measurement here |
| `cholesky/n513/b1` | 0.716207 ± 0.00287924 (W 0.00252327) | 1.33887 ± 0.0160654 (W 0.0392306) | 4.26566 ± 1.10824 (W 1.11458) | 🔵 colmat 1.87× faster than `faer` | 🔵 colmat 5.96× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n513/b1 [api-inclusive]` | 1.13202 ± 0.0086153 (W 0.0157602) | 1.58589 ± 0.033767 (W 0.0382031) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/255`, `cholesky/257`, `cholesky/511`, `cholesky/513`.

</details>

<details markdown="1">
<summary><code>triangular_solve</code>: c64, f order</summary>

### triangular_solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n1024/b1` | 0.168184 ± 0.000885042 (W 0.0042434) | 0.125036 ± 0.00216139 (W 0.000831317) | 0.187344 ± 0.00381303 (W 0.00123165) | 🔴 colmat 1.35× slower than `faer` | 🔵 colmat 1.11× faster than `lapack-aocl` |  |
| `triangular_solve/n1536/b1` | 0.32138 ± 0.00936166 (W 0.00893024) | 0.217473 ± 0.00212502 (W 0.00190375) | 0.416127 ± 0.00453045 (W 0.0028147) | 🔴 colmat 1.48× slower than `faer` | 🔵 colmat 1.29× faster than `lapack-aocl` | `!` between-start range over 5% |

### triangular_solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `triangular_solve/n255/b1` | 0.01656 ± 0.00144014 (W 0.000506151) | 0.01629 ± 7.6922e-05 (W 9.23704e-05) | 0.012939 ± 0.000178401 (W 5.12474e-05) | · | 🔴 colmat 1.28× slower than `lapack-aocl` (marginal: spread 0.71 of the difference) | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n257/b1` | 0.018179 ± 0.00039879 (W 0.000908291) | 0.016279 ± 3.61985e-05 (W 0.000856481) | 0.01265 ± 7.97308e-05 (W 7.87667e-05) | 🔴 colmat 1.12× slower than `faer` | 🔴 colmat 1.44× slower than `lapack-aocl` | dispatch-dominated (row under 20 us) |
| `triangular_solve/n511/b1` | 0.052888 ± 0.000704621 (W 0.00145933) | 0.059128 ± 0.000488187 (W 0.001302) | 0.048308 ± 0.000510654 (W 0.000746239) | 🔵 colmat 1.12× faster than `faer` | 🔴 colmat 1.09× slower than `lapack-aocl` |  |
| `triangular_solve/n513/b1` | 0.055319 ± 0.00267786 (W 0.00133507) | 0.047908 ± 0.000421913 (W 0.000829245) | 0.047039 ± 0.000789278 (W 0.000282599) | 🔴 colmat 1.15× slower than `faer` (marginal: spread 0.72 of the difference) | 🔴 colmat 1.18× slower than `lapack-aocl` (marginal: spread 0.65 of the difference) | `!` between-start range over 5% |

</details>

<details markdown="1">
<summary><code>solve</code>: c64, f order</summary>

### solve, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n1024/b1` | 6.53856 ± 0.0377995 (W 0.0723739) | 11.4539 ± 0.618726 (W 0.219172) | 7.37564 ± 0.124907 (W 0.113527) | 🔵 colmat 1.75× faster than `faer` | 🔵 colmat 1.13× faster than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n1024/b1 [api-inclusive]` | 9.75835 ± 0.0247759 (W 0.0232666) | 15.2646 ± 0.175616 (W 0.570273) | - | 🔵 colmat 1.56× faster than `faer` | - | `*` one row has no measurement here |
| `solve/n1536/b1` | 16.9815 ± 0.465149 (W 0.81884) | 27.1544 ± 0.0388665 (W 1.92452) | 16.8998 ± 0.0825306 (W 1.14544) | 🔵 colmat 1.60× faster than `faer` | · |  |
| `solve/n1536/b1 [api-inclusive]` | 36.3438 ± 0.395542 (W 0.576608) | 50.6847 ± 0.335274 (W 0.879658) | - | 🔵 colmat 1.39× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `solve/1024`, `solve/1536`.

### solve, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `solve/n255/b1` | 0.433047 ± 0.00300508 (W 0.0037066) | 0.721927 ± 0.0221264 (W 0.0222175) | 0.270902 ± 0.00394153 (W 0.00221931) | 🔵 colmat 1.67× faster than `faer` | 🔴 colmat 1.60× slower than `lapack-aocl` | `!` between-start range over 5% |
| `solve/n255/b1 [api-inclusive]` | 0.95651 ± 0.00476855 (W 0.00464976) | 0.883722 ± 0.0341908 (W 0.0406509) | - | 🔴 colmat 1.08× slower than `faer` (marginal: spread 0.93 of the difference) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n257/b1` | 0.445256 ± 0.00298801 (W 0.00277134) | 0.730137 ± 0.0174875 (W 0.0244643) | 0.30157 ± 0.00119576 (W 0.00113863) | 🔵 colmat 1.64× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` |  |
| `solve/n257/b1 [api-inclusive]` | 0.94262 ± 0.00719478 (W 0.00250917) | 0.890212 ± 0.015861 (W 0.0298473) | - | 🔴 colmat 1.06× slower than `faer` (marginal: spread 0.61 of the difference) | - | `*` one row has no measurement here |
| `solve/n511/b1` | 1.56243 ± 0.0240682 (W 0.0166734) | 3.18992 ± 0.240479 (W 0.0506823) | 1.0577 ± 0.00867411 (W 0.0128407) | 🔵 colmat 2.04× faster than `faer` | 🔴 colmat 1.48× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n511/b1 [api-inclusive]` | 3.37141 ± 0.0182745 (W 0.00366509) | 3.81452 ± 0.245359 (W 0.486667) | - | `?` not evidence vs `faer`: a row's `W` is as large as the difference (rerun) | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n513/b1` | 1.57248 ± 0.00443404 (W 0.00294143) | 3.12002 ± 0.0210231 (W 0.0799418) | 1.64383 ± 0.030742 (W 0.0256331) | 🔵 colmat 1.98× faster than `faer` | · |  |
| `solve/n513/b1 [api-inclusive]` | 3.50854 ± 0.108698 (W 0.00966477) | 5.29733 ± 0.128175 (W 0.260584) | - | 🔵 colmat 1.51× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `solve/255`, `solve/257`, `solve/511`, `solve/513`.

</details>

<details markdown="1">
<summary><code>qr_factor</code>: c64, f order</summary>

### qr_factor, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n1024/b1` | 10.2347 ± 0.424163 (W 0.561348) | 31.7817 ± 0.55589 (W 1.16613) | 39.3156 ± 0.973202 (W 2.08358) | 🔵 colmat 3.11× faster than `faer` | 🔵 colmat 3.84× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n1536/b1` | 24.829 ± 0.0754873 (W 1.39271) | 74.5936 ± 0.488548 (W 1.75504) | 85.6659 ± 1.18973 (W 2.40437) | 🔵 colmat 3.00× faster than `faer` | 🔵 colmat 3.45× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/1024`, `qr_factor/1536`.

### qr_factor, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr_factor/n255/b1` | 0.897781 ± 0.00470544 (W 0.00377415) | 2.56677 ± 0.0401336 (W 0.016126) | 2.23059 ± 0.0195429 (W 0.0326957) | 🔵 colmat 2.86× faster than `faer` | 🔵 colmat 2.48× faster than `lapack-aocl` |  |
| `qr_factor/n257/b1` | 0.920471 ± 0.00268527 (W 0.00317215) | 2.67398 ± 0.153443 (W 0.0208446) | 2.3546 ± 0.00392165 (W 0.0163091) | 🔵 colmat 2.91× faster than `faer` | 🔵 colmat 2.56× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr_factor/n511/b1` | 2.73845 ± 0.0141318 (W 0.00532987) | 8.17151 ± 0.101801 (W 0.130272) | 7.38173 ± 0.0295647 (W 0.0708036) | 🔵 colmat 2.98× faster than `faer` | 🔵 colmat 2.70× faster than `lapack-aocl` |  |
| `qr_factor/n513/b1` | 2.71909 ± 0.0553613 (W 0.00792887) | 7.44409 ± 0.0417516 (W 0.168154) | 7.49666 ± 0.0250512 (W 0.0291733) | 🔵 colmat 2.74× faster than `faer` | 🔵 colmat 2.76× faster than `lapack-aocl` |  |

Not applicable to this population's shapes and reported as skipped: `qr_factor/255`, `qr_factor/257`, `qr_factor/511`, `qr_factor/513`.

</details>

<details markdown="1">
<summary><code>qr</code>: c64, f order</summary>

### qr, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n1024/b1` | 18.6526 ± 1.00732 (W 0.716591) | 56.7903 ± 0.569099 (W 2.08603) | 68.2348 ± 14.0372 (W 3.15058) | 🔵 colmat 3.04× faster than `faer` | 🔵 colmat 3.66× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1024/b1 [api-inclusive]` | 31.1576 ± 0.146919 (W 0.795743) | 71.4532 ± 3.24963 (W 2.50634) | - | 🔵 colmat 2.29× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1536/b1` | 50.4835 ± 0.136606 (W 2.1825) | 130.597 ± 0.0943724 (W 1.98268) | 138.212 ± 5.19383 (W 2.95971) | 🔵 colmat 2.59× faster than `faer` | 🔵 colmat 2.74× faster than `lapack-aocl` | `!` between-start range over 5% |
| `qr/n1536/b1 [api-inclusive]` | 80.3318 ± 0.884404 (W 0.817563) | 161.309 ± 0.106545 (W 2.34881) | - | 🔵 colmat 2.01× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `qr/1024`, `qr/1536`.

### qr, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `qr/n255/b1` | 1.23636 ± 0.00432549 (W 0.00383281) | 3.48847 ± 0.337651 (W 0.0543006) | 3.59215 ± 0.219798 (W 0.0680868) | 🔵 colmat 2.82× faster than `faer` | 🔵 colmat 2.91× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n255/b1 [api-inclusive]` | 2.04371 ± 0.012148 (W 0.00483165) | 4.23201 ± 0.396061 (W 0.0378433) | - | 🔵 colmat 2.07× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n257/b1` | 1.25754 ± 0.012837 (W 0.00263225) | 3.58613 ± 0.0555774 (W 0.0340035) | 3.88157 ± 0.0109075 (W 0.0370076) | 🔵 colmat 2.85× faster than `faer` | 🔵 colmat 3.09× faster than `lapack-aocl` |  |
| `qr/n257/b1 [api-inclusive]` | 2.07211 ± 0.00289262 (W 0.0115689) | 4.37873 ± 0.0379443 (W 0.0606761) | - | 🔵 colmat 2.11× faster than `faer` | - | `*` one row has no measurement here |
| `qr/n511/b1` | 4.0803 ± 0.00387478 (W 0.00553618) | 12.9838 ± 0.0252144 (W 0.668705) | 11.1333 ± 0.078553 (W 0.116026) | 🔵 colmat 3.18× faster than `faer` | 🔵 colmat 2.73× faster than `lapack-aocl` |  |
| `qr/n511/b1 [api-inclusive]` | 7.12491 ± 0.220427 (W 0.625562) | 14.3834 ± 1.04769 (W 1.16627) | - | 🔵 colmat 2.02× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n513/b1` | 4.0755 ± 0.0313015 (W 0.108895) | 12.621 ± 0.0719405 (W 0.969023) | 11.6217 ± 0.189383 (W 1.79307) | 🔵 colmat 3.10× faster than `faer` | 🔵 colmat 2.85× faster than `lapack-aocl` |  |
| `qr/n513/b1 [api-inclusive]` | 7.13445 ± 0.0414802 (W 0.0779916) | 13.8032 ± 1.33761 (W 0.453212) | - | 🔵 colmat 1.93× faster than `faer` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `qr/255`, `qr/257`, `qr/511`, `qr/513`.

</details>

<details markdown="1">
<summary><code>svd_values</code>: c64, f order</summary>

### svd_values, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n1024/b1` | 119.999 ± 0.352558 (W 2.34832) | 145.382 ± 1.31539 (W 2.84162) | 156.039 ± 2.39841 (W 1.06366) | 🔵 colmat 1.21× faster than `faer` | 🔵 colmat 1.30× faster than `lapack-aocl` |  |
| `svd_values/n1024/b1 [api-inclusive]` | 120.221 ± 0.438065 (W 2.4961) | 149.99 ± 3.0704 (W 2.04263) | - | 🔵 colmat 1.25× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n1536/b1` | 327.309 ± 0.731974 (W 2.84302) | 359.494 ± 1.4399 (W 1.34758) | 443.738 ± 2.08477 (W 1.15596) | 🔵 colmat 1.10× faster than `faer` | 🔵 colmat 1.36× faster than `lapack-aocl` |  |
| `svd_values/n1536/b1 [api-inclusive]` | 334.605 ± 1.32956 (W 3.26891) | 374.554 ± 3.59269 (W 13.9371) | - | 🔵 colmat 1.12× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/1024`, `svd_values/1536`.

### svd_values, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_values/n255/b1` | 5.319 ± 0.0366583 (W 0.107004) | 12.571 ± 0.0755311 (W 0.0374906) | 5.4183 ± 0.23505 (W 0.438346) | 🔵 colmat 2.36× faster than `faer` | · | `!` between-start range over 5% |
| `svd_values/n255/b1 [api-inclusive]` | 5.27363 ± 0.0130773 (W 0.0120608) | 12.7486 ± 0.0949595 (W 0.0429839) | - | 🔵 colmat 2.42× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n257/b1` | 5.41421 ± 0.00751197 (W 0.014318) | 10.5475 ± 0.0363887 (W 0.0643771) | 5.79456 ± 0.0300781 (W 0.22917) | 🔵 colmat 1.95× faster than `faer` | 🔵 colmat 1.07× faster than `lapack-aocl` (marginal: spread 0.60 of the difference) |  |
| `svd_values/n257/b1 [api-inclusive]` | 5.41185 ± 0.00860966 (W 0.0111298) | 10.5807 ± 0.10631 (W 0.0260543) | - | 🔵 colmat 1.96× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n511/b1` | 26.103 ± 0.11748 (W 0.822702) | 38.2454 ± 0.47021 (W 0.766304) | 21.904 ± 0.38797 (W 0.335799) | 🔵 colmat 1.47× faster than `faer` | 🔴 colmat 1.19× slower than `lapack-aocl` |  |
| `svd_values/n511/b1 [api-inclusive]` | 25.9398 ± 0.0767788 (W 0.0747161) | 39.6062 ± 0.734142 (W 0.416679) | - | 🔵 colmat 1.53× faster than `faer` | - | `*` one row has no measurement here |
| `svd_values/n513/b1` | 26.4973 ± 0.0896705 (W 1.01955) | 31.0112 ± 0.117917 (W 1.01703) | 22.675 ± 0.220701 (W 0.597332) | 🔵 colmat 1.17× faster than `faer` | 🔴 colmat 1.17× slower than `lapack-aocl` |  |
| `svd_values/n513/b1 [api-inclusive]` | 26.4963 ± 0.110764 (W 0.13908) | 31.2001 ± 0.135196 (W 0.816075) | - | 🔵 colmat 1.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_values/255`, `svd_values/257`, `svd_values/511`, `svd_values/513`.

</details>

<details markdown="1">
<summary><code>svd_thin</code>: c64, f order</summary>

### svd_thin, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n1024/b1` | 157.475 ± 1.50082 (W 2.34574) | 229.197 ± 6.67844 (W 1.18247) | 273.841 ± 8.4124 (W 3.71972) | 🔵 colmat 1.46× faster than `faer` | 🔵 colmat 1.74× faster than `lapack-aocl` | `!` between-start range over 5% |
| `svd_thin/n1024/b1 [api-inclusive]` | 181.768 ± 0.363123 (W 1.27872) | 253.981 ± 4.05736 (W 5.73564) | - | 🔵 colmat 1.40× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n1536/b1` | 421.205 ± 3.07414 (W 2.90456) | 531.016 ± 4.00715 (W 3.915) | 727.031 ± 5.36425 (W 3.83449) | 🔵 colmat 1.26× faster than `faer` | 🔵 colmat 1.73× faster than `lapack-aocl` |  |
| `svd_thin/n1536/b1 [api-inclusive]` | 478.4 ± 1.21816 (W 2.64499) | 591.002 ± 2.69431 (W 5.12222) | - | 🔵 colmat 1.24× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/1024`, `svd_thin/1536`.

### svd_thin, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `svd_thin/n255/b1` | 7.44978 ± 0.175062 (W 0.095773) | 16.2151 ± 0.0272716 (W 0.0597481) | 10.7921 ± 0.0290784 (W 0.0578798) | 🔵 colmat 2.18× faster than `faer` | 🔵 colmat 1.45× faster than `lapack-aocl` |  |
| `svd_thin/n255/b1 [api-inclusive]` | 7.46601 ± 0.0128572 (W 0.0174706) | 16.7007 ± 0.0611955 (W 0.754287) | - | 🔵 colmat 2.24× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n257/b1` | 7.57345 ± 0.0358298 (W 0.466302) | 13.6102 ± 0.257209 (W 0.241156) | 11.1911 ± 0.0229619 (W 0.0605126) | 🔵 colmat 1.80× faster than `faer` | 🔵 colmat 1.48× faster than `lapack-aocl` |  |
| `svd_thin/n257/b1 [api-inclusive]` | 7.57061 ± 0.0105544 (W 0.013169) | 13.6301 ± 0.141798 (W 0.106987) | - | 🔵 colmat 1.80× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n511/b1` | 33.6278 ± 0.0655011 (W 0.373289) | 53.9436 ± 0.463194 (W 1.03637) | 39.1809 ± 0.237353 (W 1.18016) | 🔵 colmat 1.60× faster than `faer` | 🔵 colmat 1.17× faster than `lapack-aocl` |  |
| `svd_thin/n511/b1 [api-inclusive]` | 33.8647 ± 0.0673567 (W 0.508284) | 55.4619 ± 0.264431 (W 0.657711) | - | 🔵 colmat 1.64× faster than `faer` | - | `*` one row has no measurement here |
| `svd_thin/n513/b1` | 34.1739 ± 0.0147486 (W 0.222522) | 45.6071 ± 0.109469 (W 0.823952) | 39.7882 ± 0.542006 (W 1.39701) | 🔵 colmat 1.33× faster than `faer` | 🔵 colmat 1.16× faster than `lapack-aocl` |  |
| `svd_thin/n513/b1 [api-inclusive]` | 34.3381 ± 0.0503926 (W 0.56828) | 45.9414 ± 0.109529 (W 1.33751) | - | 🔵 colmat 1.34× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `svd_thin/255`, `svd_thin/257`, `svd_thin/511`, `svd_thin/513`.

</details>

<details markdown="1">
<summary><code>eigh</code>: c64, f order</summary>

### eigh, linalg-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n1024/b1` | 38.0433 ± 1.80102 (W 1.79232) | 102.493 ± 0.618641 (W 2.00539) | 492.817 ± 1.06419 (W 1.6241) | 🔵 colmat 2.69× faster than `faer` | 🔵 colmat 12.95× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n1024/b1 [api-inclusive]` | 44.9042 ± 0.224632 (W 2.03051) | 108.285 ± 1.02317 (W 1.11782) | - | 🔵 colmat 2.41× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n1536/b1` | 106.576 ± 3.17525 (W 3.03822) | 235.522 ± 3.56872 (W 1.7133) | 2040.1 ± 15.5375 (W 2.94994) | 🔵 colmat 2.21× faster than `faer` | 🔵 colmat 19.14× faster than `lapack-aocl` | `!` between-start range over 5% |
| `eigh/n1536/b1 [api-inclusive]` | 127.932 ± 0.943866 (W 1.84811) | 256.002 ± 0.626365 (W 2.63888) | - | 🔵 colmat 2.00× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/1024`, `eigh/1536`.

### eigh, linalg-boundary

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `eigh/n255/b1` | 2.10691 ± 0.0100121 (W 0.00880388) | 7.56453 ± 0.106147 (W 0.117482) | 11.3702 ± 0.0420651 (W 0.0329791) | 🔵 colmat 3.59× faster than `faer` | 🔵 colmat 5.40× faster than `lapack-aocl` |  |
| `eigh/n255/b1 [api-inclusive]` | 2.14209 ± 0.00703086 (W 0.00611473) | 7.6104 ± 0.0434353 (W 0.0554046) | - | 🔵 colmat 3.55× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n257/b1` | 2.10553 ± 0.00779429 (W 0.00419531) | 7.70471 ± 0.0394768 (W 0.0799558) | 11.791 ± 0.0814913 (W 0.0158027) | 🔵 colmat 3.66× faster than `faer` | 🔵 colmat 5.60× faster than `lapack-aocl` |  |
| `eigh/n257/b1 [api-inclusive]` | 2.1411 ± 0.00627806 (W 0.00542972) | 7.68802 ± 0.0209313 (W 0.0889286) | - | 🔵 colmat 3.59× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n511/b1` | 8.2801 ± 0.0256977 (W 0.0102359) | 26.8447 ± 0.200843 (W 0.518855) | 74.139 ± 0.701542 (W 0.656007) | 🔵 colmat 3.24× faster than `faer` | 🔵 colmat 8.95× faster than `lapack-aocl` |  |
| `eigh/n511/b1 [api-inclusive]` | 8.36202 ± 0.0250802 (W 0.014929) | 26.74 ± 0.106294 (W 0.100625) | - | 🔵 colmat 3.20× faster than `faer` | - | `*` one row has no measurement here |
| `eigh/n513/b1` | 8.3717 ± 0.0261808 (W 0.0123341) | 26.9121 ± 0.21661 (W 0.176678) | 74.454 ± 0.209844 (W 1.01438) | 🔵 colmat 3.21× faster than `faer` | 🔵 colmat 8.89× faster than `lapack-aocl` |  |
| `eigh/n513/b1 [api-inclusive]` | 8.48328 ± 0.00841579 (W 0.0150772) | 26.9978 ± 0.202624 (W 0.253655) | - | 🔵 colmat 3.18× faster than `faer` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `eigh/255`, `eigh/257`, `eigh/511`, `eigh/513`.

</details>

<details markdown="1">
<summary><code>gemm</code>: f64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.45515 ± 0.0278617 (W 0.0590833) | 2.6051 ± 0.122149 (W 0.158663) | 2.99908 ± 0.213838 (W 0.196184) | · | 🔵 colmat 1.22× faster than `lapack-aocl` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.58816 ± 0.265206 (W 0.162874) | 6.67464 ± 0.0650039 (W 0.0633154) | 9.85687 ± 0.264626 (W 0.191957) | · | 🔵 colmat 1.50× faster than `lapack-aocl` | `!` between-start range over 5% |

</details>

<details open markdown="1">
<summary><code>gemm</code>: f64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 2.4665 ± 0.0469232 (W 0.0529132) | 2.78865 ± 0.118646 (W 0.249827) | 2.53711 ± 0.307676 (W 0.0761977) | 🔵 colmat 1.13× faster than `faer` (marginal: spread 0.78 of the difference) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/1536x1536x1536/b1` | 6.55874 ± 0.0643066 (W 0.103003) | 6.63798 ± 0.0329104 (W 0.0660841) | 9.8981 ± 0.919594 (W 0.458112) | · | 🔵 colmat 1.51× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, c order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.12406 ± 0.00683034 (W 0.0237796) | 7.11982 ± 0.0216866 (W 0.047569) | 8.08583 ± 0.0579661 (W 0.0144808) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 22.596 ± 0.118667 (W 0.533717) | 22.5297 ± 0.229901 (W 0.317977) | 22.3424 ± 0.0943229 (W 0.543423) | · | · |  |

</details>

<details markdown="1">
<summary><code>gemm</code>: c64, f order</summary>

### gemm, gemm-large

Threads: `16T` (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | faer (ms) | lapack-aocl (ms) | vs `faer` | vs `lapack-aocl` | notes |
|---|---|---|---|---|---|---|
| `gemm/1024x1024x1024/b1` | 7.1186 ± 0.0247599 (W 0.0281847) | 7.12747 ± 0.0188924 (W 0.0555321) | 8.1357 ± 0.0876748 (W 0.0142442) | · | 🔵 colmat 1.14× faster than `lapack-aocl` |  |
| `gemm/1536x1536x1536/b1` | 22.3774 ± 0.00719536 (W 0.444196) | 22.4933 ± 0.259722 (W 0.206774) | 22.3274 ± 0.341015 (W 0.290065) | · | · |  |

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
- measured binary SHA-256: `3b56d80ae1d19cfe6e06465ee77d20a20c0603f941b8c1e978abe1dc82082f3c`
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-15`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 40 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `/home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/scripts/record_run.py evo2-zen5-16c-smt-off colmat-kernels-large --vendor aocl --checkout /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/colmat --upstream /home/shinaoka/work/colmat-evo2-weekly-p315.1/large-aocl/extern/upstream-faer --label evo2-large-aocl-j8592 --reps 5 --aa 3 --prime-ms 250 --threads 16 --regimes linalg-boundary,linalg-large,gemm-large --no-publish`
- harness environment: `FBENCH_ORDER` unset, `FBENCH_PROFILE=evo2-zen5-16c-smt-off`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261228T163336Z-evo2-large-aocl-j8592/`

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
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16, 12 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.
- CPU frequency / temperature: sampled every 0.2 s from sysfs: each measured CPU's cpufreq/scaling_cur_freq and the highest /sys/class/hwmon/hwmon*/temp*_input (only busy CPUs counted: readings from CPUs idle at the sample, including the scaling_min_freq idle P-state, are excluded)
  - 16T: min 2000000 kHz, mean 2923997.965 kHz, median 2973909.0 kHz; max 55.625 °C; **unobserved** (no observer CPU declared; sampled from the recorder's own CPUs); min_freq_khz 2850000 (9 cell(s), 12477 sample(s))  **WARNING: run0-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run0-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run1-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-gemm-large-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000; run2-linalg-boundary-16t.freq.csv: the measured CPUs fell to 2000000 kHz, below the profile's min_freq_khz 2850000**
  - **WARNING: sampled frequency fell below the profile's `min_freq_khz` (601 sample(s) across 9 cell(s); recorded; run kept).**
</details>

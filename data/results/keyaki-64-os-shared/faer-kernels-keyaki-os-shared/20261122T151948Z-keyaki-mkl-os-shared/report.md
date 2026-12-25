> faer workers were not pinned; to be measured again.

# `faer-kernels-keyaki-os-shared` on `keyaki-64-os-shared`

- colmat (fork, measured) commit: `93da62172a96260ae3d5ed7481690f440f58d904`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- faer rows: `faer-fork` (the provider in the measured revision; see library and upstream above); `faer-upstream` (the provider in the measured revision; see library and upstream above)
- harness commit: `3b7e15725dadbe0ddaa56021b52d6cb5540857c4`
- toolkit commit: `ec1366c391cbd5023116ddcb6fdadc9c5b76f582`
- measured binary SHA-256: `4cee43d7741bfd9ee3cf9257e89f43f4ac0924e5d57a99d2078a7befcb09ec33`
- hardware profile: `keyaki-64-os-shared`
- host role: `development` — **provisional**: recorded on a development host, superseded by the measurement host's dataset
- timestamp: `2026-11-22T16:04:54.266672Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts
- command: `scripts/record_run.py keyaki-64-os-shared faer-kernels-keyaki-os-shared --checkout extern/t4a-faer --upstream extern/upstream-faer --vendor mkl --engines faer-fork,faer-upstream,lapack-mkl --reps 5 --aa 3 --prime-ms 250 --label keyaki-mkl-os-shared`
- raw data: `data/results/keyaki-64-os-shared/faer-kernels-keyaki-os-shared/20261122T151948Z-keyaki-mkl-os-shared/`

## What was measured

- **Workload** — Direct calls into one faer revision: square and rectangular dense matrices, C (row-major) and F (column-major) order, `f64` and `c64`. A shape is `N` for square, `MxN` for rectangular, or `MxKxN` for `gemm`, which is a three-index operation and cannot be written as two. Sizes are the matrix dimensions, not a memory budget, so a case name says exactly what was factored. `gemm` measures `linalg::matmul::matmul` into a caller-prepared destination with `Accum::Replace`; there is no operator path, so one shape is one work.
  Source: The fork's own public API (`faer/src/linalg`): `matmul`, the QR factor and composite, `upgrade_householder_factor`, the block/sequence Householder apply, LU and full-pivot LU, Cholesky, triangular solve, solve, thin SVD, singular values and the symmetric/nonsymmetric eigensolvers. Inputs are seeded from the case, so `verify` and `run` measure the same matrices and a rerun is reproducible.
  Known blind spot: OS-SHARED, NOT COMPARABLE WITH THE 60T ROW: this cell measures all 64 cores (CPUs 0-63), so no CPU is left to the observing side. dockerd, tailscaled, sshd, the recorder and the agent share the measured cores; the recorder ran with the explicit os-shared override (scripts/record_run.py, profile keyaki-64-os-shared), which skips only the observer-off-measured-cores refusal and the quiet-observing-side audit. The idle guard and the boost gate stayed in force. keyaki-64's 60T row (faer-kernels-keyaki) is the clean full-machine figure.
  Known blind spot: Only the faer entry points are measured. tlinalg's packing, batch loop and lane policy, tenferro's tensor construction and dtype dispatch, and the small-`m` decode-projection shapes are other repositories' rows (tlinalg-benchmark, tenferro-benchmark).
  Known blind spot: No row allocates inside its timed `run`: the vendor row calls LAPACKE's `_work` entry points with a workspace the op allocated in `prepare`, and the faer rows call their in-place/`*_into` routes on a prepared matrix, prepared rights and a `MemStack` sized by the library's own `*_scratch`. A vendored driver family is measured column-major only, because LAPACKE's row-major path allocates a transposed copy and transposes in and out of it inside the call in every `_work` variant; a C-order cell of such a family is recorded `skipped` with that reason rather than charged a conversion the faer row does not pay. `gemm` keeps both orders (CBLAS's row-major entry point moves no data).
  Known blind spot: The owning faer routes (`PartialPivLu::new`, `Llt::new`, `qr`, `gesdd`/`syevd` wrappers, `partial_piv_lu().solve()`) allocate their outputs and their scratch inside the timed call. They are kept, as the call a user makes, but labelled `api-inclusive` and published as a separate secondary table: an `api-inclusive` row is never divided against a vendor row, whose route is the prepared one.
  Known blind spot: A library's own allocation inside a timed call is not visible to the harness's allocator probe when it happens in C: LAPACKE's non-`_work` wrappers reach libc `malloc` through `LAPACKE_malloc`. That route is not used by this harness (the probe would not see it), so the `_work` entry points are enforced by construction and by the column-major rule, not by the probe.
  Known blind spot: `gemm` covers the tall class's two Householder legs (a 16-wide basis and a 240-column target over 4096 rows: the reduction and the write-back) beside a vendor `?gemm` on the same leg. A single leg beside a vendor gemm is a diagnostic reference, not the equivalent implementation of the whole update, and the row is labelled accordingly.
  Known blind spot: `householder_apply` measures block apply and the one-block sequence form as two distinct rows, labelled with basis width min(m,n) and target width n. QR fixture preparation is outside timing. Independently varied basis/target widths and multi-panel sequences are not covered.
  Known blind spot: A copy a library makes inside its own call is that library's cost, and it is never divided against a vendor row: on a row-major matrix the fork's LU factors into a column-major copy it allocates (`lu/partial_pivoting/factor.rs:396-418`), and a row-major cell of a vendored driver family is a `skipped` cell, so no vendor ratio is formed there. Allocation performed inside the measured call stays inside the clock, and no _primary_ row does it. The fork's two row splits allocate their partial buffers inside the public call and the public scratch function does not expose them; that is the fork's cost, charged to the fork, and the owning routes that pay it are published as `api-inclusive` rows rather than divided against a vendor row.
  Known blind spot: `cholesky`, `eigh`, `solve` and `triangular_solve` are measured on square shapes only: the matrix they factor or solve with is square by definition (self-adjoint for the first two, a triangular factor for the last). `lu` and `full_piv_lu` are not gated that way -- they take the declared rectangular shapes too, with `min(m, n)` pivots and a trapezoidal `L` or `U`, which is what `dgetrf` does as well -- so a rectangular LU cell is measured in both orders beside its square one.
  Known blind spot: `f32`/`c32` are declared and measured as of `docs/harness-dtype-axis.md`; the vendor arm has a route for `gemm` in those two dtypes and reports the LAPACK families as skipped for them. The large regime's 1024 shapes, BLIS, sparse, iterative and GPU arms are later declarations, not machinery built now.
  Known blind spot: A vendor arm records the library it linked. OpenBLAS and AOCL report the kernel their runtime dispatched to (AOCL for BLIS and libflame separately); MKL names no kernel and no processor count, so its manifest leaves both empty rather than inferring them.
  Known blind spot: Known limitation: Coverage is the declared grid: f64/c64/f32/c32 at 1/4/8T for the small suite, f64/c64 at 4/8T for the large suite's 1024/1536 + boundary tier; the adoption-only 2048/3072/4096 tiers are not measured.
- **Rows** — one row per engine in every table below:
  - `faer-fork` — The measured library: the tensor4all fork (`colmat`, `[lib] name = "colmat"`) at the checkout the harness linked by path. This is the row the campaign exists for; the fork's three perf experiments and the two correctness changes land here.
    Identity: the fork revision in this run's manifest (`library.commit`), pinned by `pins/t4a-faer.rev`
    Caveat: The fork crate is `colmat` (`[lib] name = "colmat"`); the upstream baseline is `faer` (`faer_upstream = { package = "faer" }`). They are distinct Rust crate identities, but their `Mat`, `Par` and trait types are not interchangeable: every adapter is written per arm, and shared transitive dependencies can unify Cargo features, so both arms declare equivalent feature sets and the resolved lock is recorded. measured at 93da6217, colmat-rs main at the 2026-11-17 head: no tag names that revision, and the published crates.io colmat 0.34.0 was cut from e1c83482. The 2026-11-17 zen5-cpu recordings were taken at this revision.
    As measured: `faer-fork` (the provider in the measured revision; see library and upstream above)
  - `faer-upstream` — Upstream `faer` at the tag the fork is based on, in the same binary as the fork row. The baseline that says whether a fork change moved the number.
    Identity: the upstream revision in this run's manifest (`upstream.commit`), pinned by `pins/upstream-faer.rev`
    Caveat: Same crate-name and feature-unification caveat as `faer-fork`. A change to upstream at a fixed fork revision produces a different page rather than overwriting one.
    As measured: `faer-upstream` (the provider in the measured revision; see library and upstream above)
  - `lapack-mkl` — The same calls against Intel oneAPI MKL, linked from the installation `MKLROOT` names. One binary links one vendor library, so this row is measured by its own build of the harness and recorded as its own run; no page carries two vendor arms. The LP64 interface layer and the threading layer are pinned by the harness before the first MKL call, because MKL otherwise lets the environment choose them and the interface layer is an ABI.
    Identity: the MKL build recorded in this run's manifest (`providers[mkl]`)
    Caveat: MKL reports no dispatched-kernel name and no processor count, so its manifest records neither rather than inferring them. Its threading is vendor-owned, as for OpenBLAS.
    As measured: linked shared; mkl 2026.2; kernel not reported by the vendor

## Hardware

- CPU: `AMD EPYC 7702P`
- logical CPUs: `64`
- L3: `256 MiB (16 instances)`
- L3 domains: `16 MiB shared per 4-core CCX, 16 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 6.8.0-107-generic` / `x86_64`
- hostname: `ce5807ea7afe`
- CPU sets: 64T -> `0-63`

Every timed cell matches a successful verification census, including operation variants.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 3 complete process sets are recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 3.01%, worst 10700.86% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 639 of 1636 engine cells exceed 5% and carry `!`; median within-process relative SD 1.15%. A cell whose `±`, `!` or `p` is as large as the difference you are reading is not evidence of a regression.
The `vs faer-fork` column is the rotation-averaged ratio
exp(mean over starts of log(engine median / faer-fork median)),
with the per-start ratios beside it: `R > 1`
means the engine was slower than that first-declared row in that start. It removes a
row-position
effect only under one position effect shared by the engines and stable across starts,
and only where every declared engine has a measured row (`*` marks a cell where one has
no row, so no ratio there is position-balanced). `!` marks a cell where some engine's own
per-start median range exceeds 5% of its median, and `p` a balanced cell whose estimated
position-effect ratio exceeds 1.05. Flagged cells are retained, not discarded; the
between-start variation can exceed the difference being compared.
The `vs` columns mark only differences larger than the spread this run recorded for those
two rows (combined between-start SD, floored at 5%), always with the measured library as the subject:
`🔵 <row> X faster than <row>` / `🔴 <row> X slower than <row>` (the subject is the first column of the table, the compared row is named in
the cell, not only in the column header), `·` inside the band, `-` that row is not
measured in this arm. `notes` carries the cell warnings (`*` a declared row has no measurement,
`!` between-start range over 5%, `p` position effect over 5%, dispatch-dominated means the
row is under 20 us so 4T/8T pay thread-region start-up). Per-start ratios and every
chronological sample are in the run directory named at the top of this page (`run*.csv`).
These describe the recorded revisions; they are not a regression claim.

## gemm-small, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00318 ± 3.21455e-05 (W 2.4682e-05) | 0.014981 ± 0.000837968 (W 0.0010552) | 0.021651 ± 0.00189185 (W 0.000719654) | 🔵 faer-fork 4.71× faster than `faer-upstream` | 🔵 faer-fork 6.81× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01616 ± 0.000229653 (W 0.000246601) | 0.021841 ± 0.000930018 (W 0.00102608) | 0.024911 ± 0.00115214 (W 0.000546955) | 🔵 faer-fork 1.35× faster than `faer-upstream` | 🔵 faer-fork 1.54× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.014911 ± 0.000535195 (W 0.000295941) | 0.019901 ± 0.0022826 (W 0.00145385) | 0.027041 ± 0.00527802 (W 0.00109164) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.81× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

## gemm-small, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.00318 ± 2.25167e-05 (W 2.25655e-05) | 0.017381 ± 0.00096286 (W 0.000775047) | 0.024131 ± 0.00282518 (W 0.000412977) | 🔵 faer-fork 5.47× faster than `faer-upstream` | 🔵 faer-fork 7.59× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.016321 ± 3.52184e-05 (W 0.00024259) | 0.019401 ± 0.00236608 (W 0.00098693) | 0.024161 ± 0.000803513 (W 0.000632327) | 🔵 faer-fork 1.19× faster than `faer-upstream` | 🔵 faer-fork 1.48× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.013981 ± 0.000471781 (W 0.000318936) | 0.025542 ± 0.000305467 (W 0.000816163) | 0.046962 ± 0.0162844 (W 0.000943133) | 🔵 faer-fork 1.83× faster than `faer-upstream` | 🔵 faer-fork 3.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |

## gemm-small, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.01105 ± 5.04017e-05 (W 3.79645e-05) | 0.010871 ± 4.00042e-05 (W 3.37387e-05) | 0.024011 ± 0.0101013 (W 0.000974331) | · | 🔵 faer-fork 2.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.017001 ± 0.00283321 (W 0.000716296) | 0.028761 ± 0.000430155 (W 0.000823647) | 0.034852 ± 0.000334066 (W 0.00201997) | 🔵 faer-fork 1.69× faster than `faer-upstream` | 🔵 faer-fork 2.05× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.021191 ± 0.00155191 (W 0.000311561) | 0.029471 ± 0.00131592 (W 0.00131243) | 0.080264 ± 0.0209116 (W 0.0018205) | 🔵 faer-fork 1.39× faster than `faer-upstream` | 🔵 faer-fork 3.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-small, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/32x32x32/b1` | 0.011141 ± 1.76163e-05 (W 4.78884e-05) | 0.01096 ± 6.18897e-05 (W 4.30848e-05) | 0.026891 ± 0.00228762 (W 0.000959482) | · | 🔵 faer-fork 2.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/64x64x64/b1` | 0.01515 ± 0.000473075 (W 0.000154693) | 0.027391 ± 1.24727 (W 0.00151309) | 0.034282 ± 0.000895885 (W 0.00081273) | · | 🔵 faer-fork 2.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/96x96x96/b1` | 0.021241 ± 0.000416693 (W 0.000471943) | 0.031491 ± 7.84241e-05 (W 0.000831009) | 0.085715 ± 0.0127543 (W 0.00112942) | 🔵 faer-fork 1.48× faster than `faer-upstream` | 🔵 faer-fork 4.04× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-mid, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.017391 ± 0.00134016 (W 0.000340544) | 0.028451 ± 0.000461064 (W 0.00123336) | 0.039432 ± 0.00406889 (W 0.000976326) | 🔵 faer-fork 1.64× faster than `faer-upstream` | 🔵 faer-fork 2.27× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.029661 ± 0.0023694 (W 0.000472097) | 0.034141 ± 0.000919891 (W 0.00241046) | 0.069683 ± 0.00289221 (W 0.0036527) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.055933 ± 0.00281214 (W 0.0014209) | 0.056913 ± 0.00143962 (W 0.00210979) | 0.123696 ± 0.0112925 (W 0.00163829) | · | 🔵 faer-fork 2.21× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/384x384x384/b1` | 0.111776 ± 0.0152054 (W 0.000655219) | 0.117995 ± 0.010048 (W 0.0038077) | 0.200499 ± 0.0437353 (W 0.00368072) | · | 🔵 faer-fork 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/512x512x512/b1` | 0.328075 ± 0.000918858 (W 0.00265679) | 0.335856 ± 0.00309729 (W 0.00265021) | 0.414499 ± 0.0259246 (W 0.00946012) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.01503 ± 0.0481434 (W 0.0244277) | 0.994237 ± 0.0198124 (W 0.0080252) | 1.07172 ± 0.0313012 (W 0.0639394) | · | · | `!` between-start range over 5% |

## gemm-mid, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.017081 ± 0.000328512 (W 0.000296605) | 0.029751 ± 1.28722 (W 0.00103742) | 0.039042 ± 0.00274574 (W 0.00154555) | · | 🔵 faer-fork 2.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5%; dispatch-dominated (row under 20 us) |
| `gemm/192x192x192/b1` | 0.029662 ± 0.00157779 (W 0.000378298) | 0.035972 ± 0.000590034 (W 0.00105706) | 0.068243 ± 0.000773225 (W 0.00152629) | 🔵 faer-fork 1.21× faster than `faer-upstream` | 🔵 faer-fork 2.30× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/256x256x256/b1` | 0.052402 ± 0.000652917 (W 0.000184768) | 0.068083 ± 0.00715521 (W 0.00163409) | 0.139467 ± 0.023242 (W 0.00186053) | 🔵 faer-fork 1.30× faster than `faer-upstream` | 🔵 faer-fork 2.66× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.110156 ± 0.00619182 (W 0.00394338) | 0.106795 ± 0.00225587 (W 0.00172693) | 0.179269 ± 0.00222081 (W 0.00148354) | · | 🔵 faer-fork 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.329996 ± 0.00396272 (W 0.00365092) | 0.332156 ± 0.000677747 (W 0.00325656) | 0.4166 ± 0.0238365 (W 0.00604448) | · | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 1.03198 ± 0.00813034 (W 0.0112604) | 0.993657 ± 0.0156852 (W 0.00795359) | 1.11174 ± 0.0819429 (W 0.0599775) | · | 🔵 faer-fork 1.08× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-mid, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.028231 ± 0.00124613 (W 0.000374622) | 0.031261 ± 0.00458025 (W 0.000932901) | 0.059462 ± 0.00828861 (W 0.00156343) | · | 🔵 faer-fork 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/192x192x192/b1` | 0.060523 ± 0.0011375 (W 0.000741653) | 0.065043 ± 0.00220221 (W 0.00235758) | 0.144967 ± 0.00483459 (W 0.0021621) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.128946 ± 0.00141663 (W 0.00166314) | 0.130866 ± 1.27987 (W 0.0026291) | 0.244441 ± 0.0166813 (W 0.0031027) | · | 🔵 faer-fork 1.90× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.376978 ± 0.00314198 (W 0.00254429) | 0.368548 ± 0.00974553 (W 0.00445254) | 0.583808 ± 0.00709831 (W 0.0165786) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.979536 ± 0.0455354 (W 0.00895587) | 0.866581 ± 0.902135 (W 0.00476076) | 1.2764 ± 0.00761971 (W 0.036172) | · | 🔵 faer-fork 1.30× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/768x768x768/b1` | 3.97516 ± 0.0280264 (W 0.19397) | 3.96288 ± 2.17112 (W 0.0482526) | 4.01872 ± 0.278526 (W 0.246816) | · | · | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-mid, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/128x128x128/b1` | 0.030532 ± 0.0010477 (W 0.000246047) | 0.037111 ± 0.00145058 (W 0.00221222) | 0.068943 ± 0.000370446 (W 0.00219143) | 🔵 faer-fork 1.22× faster than `faer-upstream` | 🔵 faer-fork 2.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/192x192x192/b1` | 0.056623 ± 0.00243048 (W 0.000372768) | 0.062783 ± 1.23599 (W 0.000663615) | 0.143447 ± 0.0188576 (W 0.00506889) | · | 🔵 faer-fork 2.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/256x256x256/b1` | 0.125776 ± 0.00440167 (W 0.000664452) | 0.129976 ± 1.26116 (W 0.0236874) | 0.236531 ± 0.00186652 (W 0.0028585) | · | 🔵 faer-fork 1.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/384x384x384/b1` | 0.378398 ± 0.00143827 (W 0.00234978) | 0.364138 ± 0.011496 (W 0.00352913) | 0.581727 ± 0.00178646 (W 0.00408575) | · | 🔵 faer-fork 1.54× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/512x512x512/b1` | 0.969026 ± 0.10574 (W 0.00448035) | 0.916033 ± 0.034203 (W 0.00334895) | 1.29326 ± 0.0140141 (W 0.0417963) | · | 🔵 faer-fork 1.33× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/768x768x768/b1` | 3.9643 ± 0.0263651 (W 0.127938) | 3.95532 ± 0.0482798 (W 0.104102) | 3.85951 ± 0.336335 (W 0.108544) | · | · | `!` between-start range over 5% |

## gemm-tall, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.180649 ± 0.00284251 (W 0.00529203) | 0.42188 ± 0.0244617 (W 0.00526572) | 0.167808 ± 0.00292139 (W 0.00216068) | 🔵 faer-fork 2.34× faster than `faer-upstream` | 🔴 faer-fork 1.08× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x16x240/b1` | 0.344986 ± 0.0111395 (W 0.00591721) | 1.99394 ± 1.13589 (W 0.0317918) | 0.369938 ± 0.00348173 (W 0.00825273) | 🔵 faer-fork 5.78× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.110945 ± 0.000993093 (W 0.00156748) | 0.185679 ± 0.00997148 (W 0.0191679) | 0.150017 ± 0.00159215 (W 0.000706433) | 🔵 faer-fork 1.67× faster than `faer-upstream` | 🔵 faer-fork 1.35× faster than `lapack-mkl` | `!` between-start range over 5% |

## gemm-tall, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.236091 ± 0.00656982 (W 0.00282668) | 0.354077 ± 0.048197 (W 0.017506) | 0.117945 ± 0.0210079 (W 0.00231371) | 🔵 faer-fork 1.50× faster than `faer-upstream` | 🔴 faer-fork 2.00× slower than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.320135 ± 0.0217516 (W 0.00358309) | 0.310915 ± 1.05751 (W 0.00310657) | 0.63441 ± 0.0514539 (W 0.00524442) | · | 🔵 faer-fork 1.98× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.095014 ± 0.000758479 (W 0.000735601) | 0.110355 ± 0.000495076 (W 0.000822861) | 0.190869 ± 0.0183711 (W 0.00179303) | 🔵 faer-fork 1.16× faster than `faer-upstream` | 🔵 faer-fork 2.01× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-tall, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.311975 ± 0.00424771 (W 0.0111916) | 0.526775 ± 0.0376182 (W 0.0126422) | 0.342576 ± 0.00350419 (W 0.00269484) | 🔵 faer-fork 1.69× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.741985 ± 0.0211991 (W 0.00543733) | 0.736855 ± 0.0799345 (W 0.00586548) | 1.37447 ± 0.108609 (W 0.0407012) | · | 🔵 faer-fork 1.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.241702 ± 0.0204088 (W 0.00302792) | 2.39213 ± 1.73056 (W 0.00581318) | 0.860161 ± 0.00384227 (W 0.00424976) | 🔵 faer-fork 9.90× faster than `faer-upstream` | 🔵 faer-fork 3.56× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-tall, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/16x4096x240/b1` | 0.510934 ± 0.00588405 (W 0.0104672) | 0.570317 ± 0.000875576 (W 0.0095703) | 5.74827 ± 0.182846 (W 0.0570477) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 11.25× faster than `lapack-mkl` | `!` between-start range over 5% |
| `gemm/4096x16x240/b1` | 0.64029 ± 0.0445542 (W 0.00459502) | 0.815828 ± 1.22284 (W 0.0322876) | 2.41501 ± 0.961894 (W 0.0261334) | · | 🔵 faer-fork 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/4096x64x64/b1` | 0.191639 ± 0.000733362 (W 0.00226965) | 0.22083 ± 0.00245941 (W 0.00229074) | 0.42855 ± 0.0028458 (W 0.00350811) | 🔵 faer-fork 1.15× faster than `faer-upstream` | 🔵 faer-fork 2.24× faster than `lapack-mkl` |  |

## gemm-wide, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.099595 ± 0.0082469 (W 0.0021564) | 0.111126 ± 0.00481838 (W 0.200306) | 0.190329 ± 0.00953928 (W 0.00254011) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-wide, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.110955 ± 0.000745071 (W 0.00236447) | 0.181799 ± 1.12987 (W 0.0202104) | 0.150537 ± 0.000618088 (W 0.000661051) | · | 🔵 faer-fork 1.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-wide, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.195199 ± 0.00544653 (W 0.00340271) | 0.195359 ± 0.0137968 (W 0.002771) | 0.434341 ± 0.0029818 (W 0.00369575) | · | 🔵 faer-fork 2.23× faster than `lapack-mkl` | `!` between-start range over 5% |

## gemm-wide, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `gemm/64x64x4096/b1` | 0.236601 ± 0.0214397 (W 0.00342616) | 0.320835 ± 1.18154 (W 0.00408939) | 0.861791 ± 0.00189531 (W 0.00389913) | · | 🔵 faer-fork 3.64× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-small, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00652 ± 0.000446356 (W 2.51456e-05) | 0.006061 ± 2.62742e-05 (W 5.60375e-05) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.00473 ± 0.000485386 (W 2.52646e-05) | 0.00565 ± 0.000470861 (W 1.92146e-05) | - | 🔵 faer-fork 1.19× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.022352 ± 0.000846977 (W 8.28855e-05) | 0.046262 ± 0.000104835 (W 5.7517e-05) | - | 🔵 faer-fork 2.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n64/b1 [api-inclusive]` | 0.020431 ± 0.000349619 (W 6.33735e-05) | 0.026872 ± 2.00083e-05 (W 5.15286e-05) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.049472 ± 0.00128363 (W 0.000134318) | 0.157218 ± 0.0227454 (W 0.0369431) | - | 🔵 faer-fork 3.18× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.043962 ± 0.00144426 (W 7.82943e-05) | 0.074944 ± 0.0015503 (W 0.00309541) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1` | 0.120966 ± 0.001217 (W 0.000956124) | 0.176958 ± 0.000145029 (W 0.0012782) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.123736 ± 0.00141747 (W 0.0006602) | 0.177898 ± 0.000314627 (W 0.00127696) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.360837 ± 0.00460074 (W 0.00811348) | 0.698413 ± 0.00217597 (W 0.00367744) | - | 🔵 faer-fork 1.94× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.364067 ± 0.00476084 (W 0.00427461) | 0.702983 ± 0.00051183 (W 0.0046165) | - | 🔵 faer-fork 1.93× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.763126 ± 0.00605342 (W 0.00342582) | 1.7298 ± 0.0107843 (W 0.0116588) | - | 🔵 faer-fork 2.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 0.771517 ± 0.00777632 (W 0.00622661) | 1.72036 ± 0.00827142 (W 0.0129882) | - | 🔵 faer-fork 2.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.017191 ± 6.60076e-05 (W 4.36829e-05) | 0.014481 ± 0.00015308 (W 3.98271e-05) | - | 🔴 faer-fork 1.19× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.022572 ± 2.51064e-05 (W 3.19374e-05) | 0.016731 ± 6.98594e-05 (W 4.23462e-05) | - | 🔴 faer-fork 1.35× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.076373 ± 2.3094e-05 (W 0.000100031) | 0.067913 ± 0.000244199 (W 0.000106809) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.091734 ± 0.000434128 (W 0.000148244) | 0.074963 ± 0.000257003 (W 0.00015657) | - | 🔴 faer-fork 1.22× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.198549 ± 3.40637e-05 (W 0.00239317) | 0.193929 ± 0.000241109 (W 0.00123704) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.251621 ± 0.000547668 (W 0.00524459) | 0.21187 ± 0.00115518 (W 0.00147305) | - | 🔴 faer-fork 1.19× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.01544 ± 6.22923e-05 (W 7.9153e-05) | 0.016601 ± 0.000849549 (W 0.000558883) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.015441 ± 3.60555e-05 (W 4.48576e-05) | 0.022641 ± 0.0017285 (W 0.00357643) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.051292 ± 0.00309181 (W 0.00210019) | 0.052923 ± 0.0452276 (W 0.0409706) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.042232 ± 0.000196723 (W 0.00154541) | 0.105796 ± 0.0150848 (W 0.0340618) | - | 🔵 faer-fork 2.51× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.091495 ± 0.0112264 (W 0.0022817) | 0.21613 ± 0.111898 (W 0.0844122) | - | 🔵 faer-fork 2.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.073784 ± 0.00443726 (W 0.00270226) | 0.307645 ± 0.0525977 (W 0.0415708) | - | 🔵 faer-fork 4.17× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.010991 ± 4.99032e-05 (W 3.74606e-05) | 0.011951 ± 0.000144108 (W 6.53093e-05) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.01341 ± 3.64737e-05 (W 6.20588e-05) | 0.011471 ± 5.16753e-05 (W 7.00021e-05) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.041352 ± 0.000326037 (W 8.67179e-05) | 0.066213 ± 0.026705 (W 0.00627102) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n64/b1 [api-inclusive]` | 0.049002 ± 0.000875277 (W 0.000254423) | 0.054123 ± 0.00203387 (W 0.00161839) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1` | 0.093125 ± 0.000154079 (W 0.000157322) | 0.21068 ± 0.0329837 (W 0.0284555) | - | 🔵 faer-fork 2.26× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.131026 ± 0.000504322 (W 0.000559208) | 0.145247 ± 0.0085518 (W 0.023302) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1` | 0.055722 ± 0.000111355 (W 0.00117698) | 0.179438 ± 0.00242689 (W 0.00716096) | - | 🔵 faer-fork 3.22× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n32/b1 [api-inclusive]` | 0.052853 ± 0.000170001 (W 0.000149309) | 0.163278 ± 0.0105408 (W 0.00300895) | - | 🔵 faer-fork 3.09× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.230611 ± 0.00406401 (W 0.00291596) | 0.980886 ± 0.00195406 (W 0.045989) | - | 🔵 faer-fork 4.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n64/b1 [api-inclusive]` | 0.190109 ± 0.00057 (W 0.00240451) | 0.774507 ± 0.0801112 (W 0.481795) | - | 🔵 faer-fork 4.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.468463 ± 0.0088353 (W 0.00272331) | 2.30054 ± 0.113721 (W 0.0621144) | - | 🔵 faer-fork 4.91× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.494004 ± 0.00141407 (W 0.00389156) | 2.20336 ± 0.076996 (W 0.0765432) | - | 🔵 faer-fork 4.46× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n32/b1` | 0.034282 ± 5.61278e-05 (W 0.000109285) | 0.138266 ± 0.0167072 (W 0.00302609) | - | 🔵 faer-fork 4.03× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.181899 ± 0.014007 (W 0.0022467) | 0.886793 ± 0.0996801 (W 0.0612273) | - | 🔵 faer-fork 4.88× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.300584 ± 0.0164582 (W 0.00210279) | 1.82365 ± 0.295138 (W 0.0856028) | - | 🔵 faer-fork 6.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.012481 ± 5.80259e-05 (W 3.20203e-05) | 0.012991 ± 3.15753e-05 (W 3.71389e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.016291 ± 5.45619e-05 (W 7.31587e-05) | 0.012411 ± 0.000939154 (W 5.52205e-05) | - | 🔴 faer-fork 1.31× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.042012 ± 0.000104083 (W 0.000122556) | 0.075844 ± 0.00523925 (W 0.0209973) | - | 🔵 faer-fork 1.81× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.054963 ± 0.00016563 (W 9.51068e-05) | 0.056763 ± 0.00126065 (W 0.00828352) | - | · | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.090144 ± 0.000252389 (W 8.42573e-05) | 0.222261 ± 4.68085 (W 0.0293301) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.141327 ± 0.000219317 (W 0.000280764) | 0.174448 ± 2.5687 (W 0.0143215) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1` | 0.268633 ± 0.000786052 (W 0.0013105) | 0.281063 ± 0.00080767 (W 0.00183899) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.278783 ± 0.000974965 (W 0.0015289) | 0.282383 ± 0.00067309 (W 0.00128433) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.873841 ± 0.00248909 (W 0.00288115) | 1.10606 ± 0.00132508 (W 0.0054891) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 0.875511 ± 0.00138568 (W 0.00530032) | 1.1224 ± 6.30244 (W 0.00477108) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 1.76671 ± 0.0542371 (W 0.00713645) | 2.84718 ± 0.020975 (W 0.0441043) | - | 🔵 faer-fork 1.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 1.79837 ± 0.110465 (W 0.00852747) | 2.80377 ± 0.0257639 (W 0.0318755) | - | 🔵 faer-fork 1.56× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n32/b1` | 0.075763 ± 0.000124808 (W 8.43048e-05) | 0.160097 ± 0.000324747 (W 0.000962697) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.076194 ± 0.000120554 (W 0.000104376) | 0.160488 ± 0.000409512 (W 0.00109122) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.269002 ± 0.00272284 (W 0.0030157) | 0.570777 ± 0.00156864 (W 0.00162263) | - | 🔵 faer-fork 2.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.264483 ± 0.000708306 (W 0.00151613) | 0.572707 ± 0.00127553 (W 0.00235611) | - | 🔵 faer-fork 2.17× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.600828 ± 0.0127913 (W 0.00203083) | 1.28566 ± 0.0011297 (W 0.001703) | - | 🔵 faer-fork 2.14× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 0.600429 ± 0.00040129 (W 0.00207798) | 1.28929 ± 0.00278086 (W 0.0020103) | - | 🔵 faer-fork 2.15× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n32/b1` | 0.00173 ± 5.7735e-06 (W 2.11707e-05) | 0.00104 ± 5.7735e-06 (W 7.60263e-05) | - | 🔴 faer-fork 1.66× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00378 ± 5.7735e-06 (W 1.7782e-05) | 0.00234 ± 1.1547e-05 (W 8.63551e-05) | - | 🔴 faer-fork 1.62× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.006221 ± 1.70392e-05 (W 3.19875e-05) | 0.00398 ± 5.7735e-07 (W 8.41142e-05) | - | 🔴 faer-fork 1.56× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

## linalg-small, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00418 ± 1e-05 (W 2.81993e-05) | 0.00442 ± 5.7735e-06 (W 4.90836e-05) | 0.006061 ± 3.45977e-05 (W 2.76442e-05) | 🔵 faer-fork 1.06× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.005341 ± 2.0664e-05 (W 2.94313e-05) | 0.00555 ± 1.95021e-05 (W 2.36474e-05) | - | · | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.01547 ± 0.00088385 (W 6.39476e-05) | 0.023321 ± 0.000160728 (W 9.65401e-05) | 0.022621 ± 5.1316e-05 (W 8.74025e-05) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1 [api-inclusive]` | 0.01868 ± 0.00012141 (W 3.37668e-05) | 0.026451 ± 5.80259e-05 (W 4.35798e-05) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `cholesky/n96/b1` | 0.039412 ± 0.00149958 (W 5.65685e-05) | 0.076514 ± 0.00804341 (W 0.0209941) | 0.057413 ± 0.000174738 (W 0.000107593) | 🔵 faer-fork 1.94× faster than `faer-upstream` | 🔵 faer-fork 1.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.043492 ± 0.000178979 (W 0.000102948) | 0.075064 ± 0.00423911 (W 0.00676465) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1` | 0.120916 ± 0.000560687 (W 0.00112264) | 0.177028 ± 0.000741741 (W 0.00131016) | 0.183949 ± 0.0893953 (W 0.00247227) | 🔵 faer-fork 1.46× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n32/b1 [api-inclusive]` | 0.122405 ± 0.00155607 (W 0.000330315) | 0.177999 ± 0.00110147 (W 0.00244711) | - | 🔵 faer-fork 1.45× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.365997 ± 0.00250819 (W 0.00458752) | 0.696903 ± 0.00143816 (W 0.00511113) | 0.598838 ± 0.00380435 (W 0.00526345) | 🔵 faer-fork 1.90× faster than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` |  |
| `eigh/n64/b1 [api-inclusive]` | 0.372098 ± 0.00330879 (W 0.00316068) | 0.705093 ± 0.00193891 (W 0.00459023) | - | 🔵 faer-fork 1.89× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 0.760376 ± 0.00838384 (W 0.00690166) | 1.7404 ± 0.0104336 (W 0.0123544) | 1.29712 ± 0.05768 (W 0.0314742) | 🔵 faer-fork 2.29× faster than `faer-upstream` | 🔵 faer-fork 1.71× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n96/b1 [api-inclusive]` | 0.772576 ± 0.00154266 (W 0.00513809) | 1.72656 ± 0.00207606 (W 0.00957797) | - | 🔵 faer-fork 2.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.017391 ± 0.000167033 (W 3.31994e-05) | 0.01417 ± 1.70392e-05 (W 2.7098e-05) | - | 🔴 faer-fork 1.23× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.019591 ± 0.000110636 (W 5.45894e-05) | 0.016421 ± 7.76745e-05 (W 5.79672e-05) | - | 🔴 faer-fork 1.19× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `full_piv_lu/n64/b1` | 0.076014 ± 0.000245832 (W 0.000169356) | 0.067913 ± 0.000142244 (W 8.69437e-05) | - | 🔴 faer-fork 1.12× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.081073 ± 0.000234578 (W 0.000137642) | 0.073663 ± 0.000220001 (W 0.00108584) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.199559 ± 0.000731615 (W 0.0011557) | 0.193799 ± 0.00052017 (W 0.00111285) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.22816 ± 0.000561258 (W 0.00607788) | 0.20898 ± 0.000483839 (W 0.00241287) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.016301 ± 0.000101489 (W 8.6274e-05) | 0.017831 ± 0.00364421 (W 0.00131664) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.016271 ± 4.04145e-05 (W 6.28188e-05) | 0.020221 ± 0.00253533 (W 0.00322024) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.046852 ± 0.00894608 (W 0.000724798) | 0.054702 ± 0.0353747 (W 0.0397181) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.034171 ± 0.00143525 (W 0.000341463) | 0.115455 ± 0.0163598 (W 0.0243671) | - | 🔵 faer-fork 3.38× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.084044 ± 0.0137804 (W 0.00100208) | 0.329515 ± 0.0524517 (W 0.062161) | - | 🔵 faer-fork 3.92× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.058893 ± 0.0064612 (W 0.00133167) | 0.327385 ± 0.0255389 (W 0.0562782) | - | 🔵 faer-fork 5.56× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.00855 ± 0.000134686 (W 0.000101249) | 0.00923 ± 2.28108e-05 (W 5.43903e-05) | 0.015901 ± 0.000231085 (W 0.000169423) | 🔵 faer-fork 1.08× faster than `faer-upstream` | 🔵 faer-fork 1.86× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.010621 ± 6.00028e-05 (W 8.46599e-05) | 0.011291 ± 4.7648e-05 (W 4.055e-05) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n64/b1` | 0.033822 ± 0.00010583 (W 0.000216586) | 0.058063 ± 0.000462313 (W 0.0176496) | 0.049833 ± 0.000340783 (W 0.000157214) | 🔵 faer-fork 1.72× faster than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.038522 ± 0.000280566 (W 0.00022154) | 0.050673 ± 0.000902053 (W 0.00112274) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.077684 ± 0.000102211 (W 0.000223392) | 0.192149 ± 0.0401888 (W 0.0414051) | 0.106295 ± 0.000897905 (W 0.00131823) | 🔵 faer-fork 2.47× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.106965 ± 0.000686389 (W 0.000578902) | 0.160598 ± 0.00368011 (W 0.0143316) | - | 🔵 faer-fork 1.50× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n32/b1` | 0.046862 ± 0.000106927 (W 0.000187209) | 0.159127 ± 0.00396724 (W 0.00303421) | 0.035392 ± 0.000109697 (W 0.000196871) | 🔵 faer-fork 3.40× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.050042 ± 6.65833e-05 (W 0.000180242) | 0.146717 ± 9.06312 (W 0.00268425) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.172188 ± 0.00042523 (W 0.00140415) | 0.881792 ± 0.0232679 (W 0.0208901) | 0.138037 ± 0.000793725 (W 0.00223678) | 🔵 faer-fork 5.12× faster than `faer-upstream` | 🔴 faer-fork 1.25× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.179099 ± 0.000357911 (W 0.00148345) | 0.938294 ± 0.0650626 (W 0.0304155) | - | 🔵 faer-fork 5.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.390479 ± 0.00176529 (W 0.00317592) | 2.07072 ± 0.247992 (W 0.0774541) | 0.315225 ± 0.000718424 (W 0.002439) | 🔵 faer-fork 5.30× faster than `faer-upstream` | 🔴 faer-fork 1.24× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.472182 ± 0.00110463 (W 0.00316959) | 2.33666 ± 0.383258 (W 0.0841481) | - | 🔵 faer-fork 4.95× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n32/b1` | 0.026161 ± 7.0713e-05 (W 0.000116667) | 0.126426 ± 0.010336 (W 0.00255921) | 0.01776 ± 0.00100787 (W 5.23278e-05) | 🔵 faer-fork 4.83× faster than `faer-upstream` | 🔴 faer-fork 1.47× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr_factor/n64/b1` | 0.109965 ± 0.000250599 (W 0.000163123) | 0.775937 ± 0.0115623 (W 0.08996) | 0.079464 ± 8.08723e-05 (W 9.9971e-05) | 🔵 faer-fork 7.06× faster than `faer-upstream` | 🔴 faer-fork 1.38× slower than `lapack-mkl` |  |
| `qr_factor/n96/b1` | 0.238932 ± 0.00051967 (W 0.00262528) | 1.33476 ± 0.22156 (W 0.0550994) | 0.235831 ± 0.00290025 (W 0.00194969) | 🔵 faer-fork 5.59× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n32/b1` | 0.01081 ± 0.000133167 (W 6.32321e-05) | 0.009941 ± 2.3388e-05 (W 2.73368e-05) | 0.016141 ± 0.000191338 (W 6.42977e-05) | 🔴 faer-fork 1.09× slower than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `solve/n32/b1 [api-inclusive]` | 0.01306 ± 5.74195e-05 (W 3.38718e-05) | 0.012111 ± 1.00167e-05 (W 4.12468e-05) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `solve/n64/b1` | 0.038272 ± 0.000228321 (W 7.27819e-05) | 0.060133 ± 0.0269176 (W 0.0241511) | 0.050012 ± 9.03715e-05 (W 0.00173487) | 🔵 faer-fork 1.57× faster than `faer-upstream` | 🔵 faer-fork 1.31× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n64/b1 [api-inclusive]` | 0.043392 ± 0.000248797 (W 6.26897e-05) | 0.054402 ± 0.0104866 (W 0.00594676) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.084424 ± 0.000299595 (W 6.49615e-05) | 0.19989 ± 0.0220225 (W 0.0290546) | 0.106145 ± 0.000235867 (W 0.00144788) | 🔵 faer-fork 2.37× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.116595 ± 0.000202057 (W 0.00054024) | 0.157327 ± 0.00894699 (W 0.00557865) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n32/b1` | 0.271833 ± 0.000277369 (W 0.00142535) | 0.284073 ± 0.000491952 (W 0.00131121) | 0.306365 ± 0.0009999 (W 0.00331431) | · | 🔵 faer-fork 1.13× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.282724 ± 0.000647611 (W 0.00129962) | 0.285483 ± 0.000261075 (W 0.00162914) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 0.876381 ± 0.000771855 (W 0.00464475) | 1.14847 ± 0.00847116 (W 0.00673209) | 1.37504 ± 0.0209848 (W 0.0113142) | 🔵 faer-fork 1.31× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 0.882962 ± 0.00418073 (W 0.00379779) | 7.4575 ± 5.44041 (W 0.01908) | - | 🔵 faer-fork 8.45× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 1.76592 ± 0.0512157 (W 0.00671249) | 2.81945 ± 0.0859173 (W 0.0508659) | 2.45253 ± 0.00715951 (W 0.00599373) | 🔵 faer-fork 1.60× faster than `faer-upstream` | 🔵 faer-fork 1.39× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n96/b1 [api-inclusive]` | 1.79 ± 0.114356 (W 0.0109623) | 2.82129 ± 0.0218138 (W 0.0291857) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n32/b1` | 0.075493 ± 0.000173811 (W 5.9844e-05) | 0.162398 ± 9.45163e-05 (W 0.00127672) | 0.073823 ± 0.000243968 (W 0.00147686) | 🔵 faer-fork 2.15× faster than `faer-upstream` | · |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.075833 ± 0.000106616 (W 5.23192e-05) | 0.162968 ± 0.000262508 (W 0.00110414) | - | 🔵 faer-fork 2.15× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.270073 ± 0.00062482 (W 0.00115327) | 0.590868 ± 0.00104006 (W 0.00166863) | 0.369477 ± 0.0019648 (W 0.00253006) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.266802 ± 0.000615061 (W 0.00132943) | 0.591318 ± 0.000970069 (W 0.00246315) | - | 🔵 faer-fork 2.22× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 0.609079 ± 0.000505668 (W 0.00308579) | 1.29297 ± 0.00155642 (W 0.00195043) | 0.864241 ± 0.00359489 (W 0.00175996) | 🔵 faer-fork 2.12× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 0.610689 ± 0.00081617 (W 0.00135372) | 1.29628 ± 0.00347207 (W 0.00278327) | - | 🔵 faer-fork 2.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n32/b1` | 0.00162 ± 1e-05 (W 2.58844e-05) | 0.001 ± 5.7735e-06 (W 2.16795e-05) | - | 🔴 faer-fork 1.62× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00348 ± 1.52753e-05 (W 2.81993e-05) | 0.00224 ± 5.7735e-06 (W 2.50998e-05) | - | 🔴 faer-fork 1.55× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.00554 ± 6.08276e-06 (W 3.16433e-05) | 0.00365 ± 2.09841e-05 (W 9.03006e-05) | - | 🔴 faer-fork 1.52× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

## linalg-small, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00967 ± 0.000655187 (W 2.91428e-05) | 0.012461 ± 1.57162e-05 (W 1.64712e-05) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008951 ± 5.50757e-06 (W 2.53239e-05) | 0.008721 ± 0.00060682 (W 0.00104508) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.046152 ± 0.00120956 (W 0.000138051) | 0.097155 ± 4.16333e-05 (W 0.00104885) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n64/b1 [api-inclusive]` | 0.046663 ± 0.0001705 (W 4.93488e-05) | 0.044042 ± 6.08276e-05 (W 0.000218376) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n96/b1` | 0.123346 ± 0.00183992 (W 0.00140988) | 0.169878 ± 0.000805564 (W 0.00432937) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n96/b1 [api-inclusive]` | 0.123035 ± 0.00209527 (W 0.000122556) | 0.120795 ± 1.27332 (W 0.00835212) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1` | 0.163957 ± 0.00200821 (W 0.00153889) | 0.20869 ± 0.000232451 (W 0.00137551) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n32/b1 [api-inclusive]` | 0.165458 ± 0.00124873 (W 0.0020635) | 0.21955 ± 7.02163e-05 (W 0.00134701) | - | 🔵 faer-fork 1.33× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.539615 ± 0.00316725 (W 0.00746959) | 0.867682 ± 0.00664343 (W 0.00593489) | - | 🔵 faer-fork 1.61× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1 [api-inclusive]` | 0.555947 ± 0.00356997 (W 0.00473962) | 0.900323 ± 0.00794242 (W 0.0128102) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n96/b1` | 1.14827 ± 0.00239757 (W 0.00332587) | 2.12312 ± 0.0351152 (W 0.0189121) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n96/b1 [api-inclusive]` | 1.17308 ± 0.0213905 (W 0.00447148) | 2.20284 ± 0.0115754 (W 0.0258639) | - | 🔵 faer-fork 1.88× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.025461 ± 5.45924e-05 (W 3.3975e-05) | 0.020531 ± 1e-05 (W 5.4037e-05) | - | 🔴 faer-fork 1.24× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.032192 ± 0.0045181 (W 0.00292527) | 0.023331 ± 2.6839e-05 (W 7.23187e-05) | - | 🔴 faer-fork 1.38× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n64/b1` | 0.141537 ± 0.000380832 (W 0.00116609) | 0.131546 ± 3.99625e-05 (W 0.00119673) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.163267 ± 0.000217249 (W 0.00121915) | 0.140057 ± 0.000277345 (W 0.00133276) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.394018 ± 0.00280443 (W 0.00229746) | 0.391749 ± 0.000706824 (W 0.00158165) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.515664 ± 0.00112545 (W 0.00408295) | 0.405189 ± 0.00111454 (W 0.0026316) | - | 🔴 faer-fork 1.27× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.024421 ± 0.00194301 (W 0.000439056) | 0.040512 ± 0.000306431 (W 0.000175869) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.021061 ± 0.000589845 (W 0.000402952) | 0.043132 ± 0.00664824 (W 0.00434739) | - | 🔵 faer-fork 2.05× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.069833 ± 0.00126644 (W 0.000888485) | 0.201 ± 0.0295306 (W 0.0745647) | - | 🔵 faer-fork 2.88× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.057453 ± 0.00139431 (W 0.00127945) | 0.20738 ± 0.0298476 (W 0.0548837) | - | 🔵 faer-fork 3.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.159437 ± 0.00570282 (W 0.0044013) | 0.216201 ± 0.0886242 (W 0.209273) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.125626 ± 0.00492364 (W 0.00106516) | 0.404259 ± 0.112686 (W 0.153089) | - | 🔵 faer-fork 3.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.019281 ± 6.08276e-05 (W 7.56968e-05) | 0.016481 ± 0.00012287 (W 2.67058e-05) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.023462 ± 0.000101933 (W 8.56691e-05) | 0.017151 ± 0.000315647 (W 9.0759e-05) | - | 🔴 faer-fork 1.37× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.079474 ± 0.000205695 (W 0.000199876) | 0.082534 ± 0.000175784 (W 0.000180056) | - | · | - | `*` one row has no measurement here |
| `lu/n64/b1 [api-inclusive]` | 0.093664 ± 0.00011537 (W 0.000140012) | 0.078594 ± 0.000624286 (W 0.000161788) | - | 🔴 faer-fork 1.19× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.21278 ± 0.00912563 (W 0.00539537) | 0.235131 ± 0.00614939 (W 0.0089696) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.343346 ± 0.0064949 (W 0.00709858) | 0.247051 ± 0.00299877 (W 0.0100515) | - | 🔴 faer-fork 1.39× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n32/b1` | 0.111485 ± 0.00098528 (W 0.000372426) | 0.234541 ± 0.00821405 (W 0.00650568) | - | 🔵 faer-fork 2.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n32/b1 [api-inclusive]` | 0.108016 ± 0.000444972 (W 0.000310719) | 0.2068 ± 0.00524789 (W 0.00522823) | - | 🔵 faer-fork 1.91× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1` | 0.410949 ± 0.0134923 (W 0.00196068) | 1.24068 ± 0.0145776 (W 0.0447922) | - | 🔵 faer-fork 3.02× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n64/b1 [api-inclusive]` | 0.444211 ± 0.007671 (W 0.00352967) | 0.971596 ± 0.242034 (W 0.0477119) | - | 🔵 faer-fork 2.19× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.751146 ± 0.0163946 (W 0.00326375) | 2.84118 ± 0.135307 (W 0.126622) | - | 🔵 faer-fork 3.78× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1 [api-inclusive]` | 0.933425 ± 0.016211 (W 0.00611282) | 3.16069 ± 0.25137 (W 0.0386641) | - | 🔵 faer-fork 3.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n32/b1` | 0.059133 ± 0.00012822 (W 0.000214651) | 0.160368 ± 0.000284488 (W 0.00201454) | - | 🔵 faer-fork 2.71× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr_factor/n64/b1` | 0.245212 ± 0.0123827 (W 0.00232809) | 0.781107 ± 0.0375468 (W 0.0479101) | - | 🔵 faer-fork 3.19× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n96/b1` | 0.463232 ± 0.00671214 (W 0.00815374) | 2.08218 ± 0.0996374 (W 0.217864) | - | 🔵 faer-fork 4.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n32/b1` | 0.021871 ± 3e-05 (W 5.78792e-05) | 0.018871 ± 0.00011 (W 4.69042e-05) | - | 🔴 faer-fork 1.16× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n32/b1 [api-inclusive]` | 0.027802 ± 0.000119528 (W 2.83249e-05) | 0.019101 ± 2.08167e-05 (W 2.30217e-05) | - | 🔴 faer-fork 1.46× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.082024 ± 0.000323471 (W 0.000245662) | 0.085764 ± 0.000340343 (W 0.000109681) | - | · | - | `*` one row has no measurement here |
| `solve/n64/b1 [api-inclusive]` | 0.102805 ± 0.00013 (W 0.000118025) | 0.082344 ± 0.00197494 (W 0.000261304) | - | 🔴 faer-fork 1.25× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n96/b1` | 0.19592 ± 0.00269138 (W 0.00539197) | 0.242131 ± 0.00638475 (W 0.00853679) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n96/b1 [api-inclusive]` | 0.375588 ± 0.00336986 (W 0.0042917) | 0.255722 ± 0.00305133 (W 0.00323215) | - | 🔴 faer-fork 1.47× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1` | 0.357627 ± 0.000918767 (W 0.0013615) | 0.367428 ± 0.000576773 (W 0.00250938) | - | · | - | `*` one row has no measurement here |
| `svd_thin/n32/b1 [api-inclusive]` | 0.349006 ± 0.000697639 (W 0.00211729) | 0.368918 ± 0.000538532 (W 0.0016807) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 1.24613 ± 0.00265649 (W 0.00921353) | 1.52858 ± 0.0118553 (W 0.0133438) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1 [api-inclusive]` | 1.26966 ± 0.00356287 (W 0.00293775) | 1.53377 ± 0.0121528 (W 0.011562) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1` | 2.53716 ± 0.00355659 (W 0.00785784) | 3.89297 ± 0.0141733 (W 0.0869595) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n96/b1 [api-inclusive]` | 2.5887 ± 0.0045086 (W 0.00737722) | 3.90168 ± 0.0840822 (W 0.0677333) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n32/b1` | 0.098445 ± 0.000143643 (W 0.00111971) | 0.188249 ± 0.000164621 (W 0.00109505) | - | 🔵 faer-fork 1.91× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n32/b1 [api-inclusive]` | 0.099075 ± 0.000370405 (W 0.000185114) | 0.189399 ± 0.000141892 (W 0.00123136) | - | 🔵 faer-fork 1.91× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.43768 ± 0.00106077 (W 0.00193979) | 0.784217 ± 0.000592481 (W 0.00259844) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1 [api-inclusive]` | 0.440461 ± 0.00164308 (W 0.00335788) | 0.785637 ± 0.000942974 (W 0.00126283) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 1.08083 ± 0.00142391 (W 0.00146452) | 1.87295 ± 0.0021575 (W 0.0026098) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1 [api-inclusive]` | 1.08443 ± 0.0022397 (W 0.00168969) | 1.87301 ± 0.00307002 (W 0.00122525) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n32/b1` | 0.00273 ± 1.1547e-05 (W 2.60768e-05) | 0.00187 ± 5.7735e-06 (W 2.34521e-05) | - | 🔴 faer-fork 1.46× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.00647 ± 0.000361732 (W 3.08917e-05) | 0.00465 ± 1.58219e-05 (W 8.5154e-05) | - | 🔴 faer-fork 1.39× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.011381 ± 0.000100732 (W 4.45904e-05) | 0.00856 ± 2.5697e-05 (W 6.47016e-05) | - | 🔴 faer-fork 1.33× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

## linalg-small, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n32/b1` | 0.00742 ± 2.60832e-05 (W 4.32007e-05) | 0.00743 ± 1.67432e-05 (W 3.69635e-05) | 0.011491 ± 1.09697e-05 (W 3.57953e-05) | · | 🔵 faer-fork 1.55× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `cholesky/n32/b1 [api-inclusive]` | 0.008981 ± 0.000661514 (W 2.80054e-05) | 0.00767 ± 0.000623899 (W 5.55185e-05) | - | 🔴 faer-fork 1.17× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5%; dispatch-dominated (row under 20 us) |
| `cholesky/n64/b1` | 0.039552 ± 0.00128578 (W 0.000104562) | 0.044392 ± 3.78594e-05 (W 0.000162788) | 0.063193 ± 0.000262298 (W 0.000278783) | 🔵 faer-fork 1.12× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n64/b1 [api-inclusive]` | 0.045542 ± 0.00122859 (W 9.28019e-05) | 0.042912 ± 0.00328514 (W 8.29168e-05) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n96/b1` | 0.108845 ± 0.000114136 (W 0.00183847) | 0.116146 ± 0.0055014 (W 0.013632) | 0.175838 ± 0.000223681 (W 0.00117638) | 🔵 faer-fork 1.07× faster than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n96/b1 [api-inclusive]` | 0.120896 ± 0.000401497 (W 0.000133252) | 0.116626 ± 3.38695 (W 0.00215557) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n32/b1` | 0.164368 ± 0.00270188 (W 0.00253422) | 0.2093 ± 0.000168226 (W 0.00140325) | 0.251902 ± 0.00220183 (W 0.00213136) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.53× faster than `lapack-mkl` |  |
| `eigh/n32/b1 [api-inclusive]` | 0.167337 ± 0.00183985 (W 0.00198753) | 0.219571 ± 0.000712671 (W 0.00139135) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n64/b1` | 0.542405 ± 0.00130833 (W 0.00272926) | 0.870172 ± 0.00249981 (W 0.0036254) | 1.10385 ± 0.0602859 (W 0.0123329) | 🔵 faer-fork 1.60× faster than `faer-upstream` | 🔵 faer-fork 2.04× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n64/b1 [api-inclusive]` | 0.554467 ± 0.0128886 (W 0.00493519) | 0.901393 ± 2.56537 (W 0.0284932) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n96/b1` | 1.15233 ± 0.00910264 (W 0.00819909) | 2.13143 ± 0.00688015 (W 0.0246014) | 2.15197 ± 0.0752376 (W 0.0249057) | 🔵 faer-fork 1.85× faster than `faer-upstream` | 🔵 faer-fork 1.87× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n96/b1 [api-inclusive]` | 1.17652 ± 0.00890723 (W 0.00643322) | 2.19881 ± 0.0159466 (W 0.0536819) | - | 🔵 faer-fork 1.87× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1` | 0.025351 ± 2.51661e-05 (W 4.67354e-05) | 0.020601 ± 1e-05 (W 0.00104138) | - | 🔴 faer-fork 1.23× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n32/b1 [api-inclusive]` | 0.028692 ± 1.70392e-05 (W 8.72771e-05) | 0.023221 ± 3.751e-05 (W 6.05805e-05) | - | 🔴 faer-fork 1.24× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1` | 0.140136 ± 0.000101589 (W 0.000123484) | 0.130707 ± 7.55667e-05 (W 0.00149176) | - | 🔴 faer-fork 1.07× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n64/b1 [api-inclusive]` | 0.150127 ± 0.000479104 (W 0.000170792) | 0.135186 ± 6.80686e-05 (W 0.00125884) | - | 🔴 faer-fork 1.11× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1` | 0.392828 ± 0.000428991 (W 0.00207978) | 0.389598 ± 0.00191602 (W 0.00209359) | - | · | - | `*` one row has no measurement here |
| `full_piv_lu/n96/b1 [api-inclusive]` | 0.490293 ± 0.00182754 (W 0.00289988) | 0.396139 ± 0.000310054 (W 0.00151786) | - | 🔴 faer-fork 1.24× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n32/b1 [block(basis=32,target=32)]` | 0.023721 ± 0.00159009 (W 0.00040041) | 0.040742 ± 0.000430039 (W 0.00107618) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n32/b1 [sequence(basis=32,target=32)]` | 0.020791 ± 0.000578129 (W 0.000211258) | 0.043942 ± 0.00317625 (W 0.00583471) | - | 🔵 faer-fork 2.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [block(basis=64,target=64)]` | 0.058833 ± 0.013004 (W 0.00204771) | 0.096004 ± 0.00746183 (W 0.0735837) | - | 🔵 faer-fork 1.63× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n64/b1 [sequence(basis=64,target=64)]` | 0.053133 ± 0.00585697 (W 0.0016804) | 0.130066 ± 0.0275341 (W 0.0539771) | - | 🔵 faer-fork 2.45× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [block(basis=96,target=96)]` | 0.120056 ± 0.0205344 (W 0.00220363) | 0.224231 ± 0.120861 (W 0.15322) | - | 🔵 faer-fork 1.87× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n96/b1 [sequence(basis=96,target=96)]` | 0.100905 ± 0.00347491 (W 0.0156721) | 0.293864 ± 0.15749 (W 0.119829) | - | 🔵 faer-fork 2.91× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n32/b1` | 0.01714 ± 3.50761e-05 (W 8.2342e-05) | 0.014501 ± 0.000104403 (W 4.78351e-05) | 0.023321 ± 9.16515e-05 (W 0.000123868) | 🔴 faer-fork 1.18× slower than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` | dispatch-dominated (row under 20 us) |
| `lu/n32/b1 [api-inclusive]` | 0.020301 ± 0.00011 (W 8.44393e-05) | 0.017121 ± 4.96689e-05 (W 5.29641e-05) | - | 🔴 faer-fork 1.19× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n64/b1` | 0.072063 ± 0.000127555 (W 0.000153331) | 0.065783 ± 0.000121244 (W 6.58027e-05) | 0.111485 ± 0.000180093 (W 0.000145562) | 🔴 faer-fork 1.10× slower than `faer-upstream` | 🔵 faer-fork 1.55× faster than `lapack-mkl` |  |
| `lu/n64/b1 [api-inclusive]` | 0.082404 ± 8.14453e-05 (W 0.000104738) | 0.075464 ± 0.000731307 (W 0.000207235) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n96/b1` | 0.187179 ± 0.00631784 (W 0.00424793) | 0.223811 ± 1.27261 (W 0.0131545) | 0.275013 ± 0.000102144 (W 0.0019013) | · | 🔵 faer-fork 1.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n96/b1 [api-inclusive]` | 0.312565 ± 0.00529314 (W 0.00767837) | 0.236241 ± 0.00251078 (W 0.00714289) | - | 🔴 faer-fork 1.32× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n32/b1` | 0.100425 ± 0.000168277 (W 0.000415854) | 0.21692 ± 0.00286643 (W 0.00664193) | 0.075884 ± 4.16333e-05 (W 9.5652e-05) | 🔵 faer-fork 2.16× faster than `faer-upstream` | 🔴 faer-fork 1.32× slower than `lapack-mkl` |  |
| `qr/n32/b1 [api-inclusive]` | 0.104965 ± 0.00021166 (W 0.000439852) | 0.208029 ± 0.00198916 (W 0.00569665) | - | 🔵 faer-fork 1.98× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n64/b1` | 0.333846 ± 0.00313793 (W 0.0026748) | 1.15409 ± 0.0193059 (W 0.0561124) | 0.336886 ± 0.00904707 (W 0.00326135) | 🔵 faer-fork 3.46× faster than `faer-upstream` | · |  |
| `qr/n64/b1 [api-inclusive]` | 0.4289 ± 0.00225372 (W 0.0043267) | 1.18207 ± 0.178003 (W 0.114512) | - | 🔵 faer-fork 2.76× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n96/b1` | 0.665202 ± 0.00772118 (W 0.00906219) | 2.62237 ± 0.0462624 (W 0.123734) | 0.875341 ± 0.00217441 (W 0.00902759) | 🔵 faer-fork 3.94× faster than `faer-upstream` | 🔵 faer-fork 1.32× faster than `lapack-mkl` |  |
| `qr/n96/b1 [api-inclusive]` | 0.909783 ± 0.0114151 (W 0.00536605) | 3.22781 ± 0.524112 (W 0.116433) | - | 🔵 faer-fork 3.55× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n32/b1` | 0.049702 ± 0.000966606 (W 0.000250272) | 0.169588 ± 9.06034 (W 0.00658493) | 0.036102 ± 0.000121985 (W 7.08322e-05) | · | 🔴 faer-fork 1.38× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n64/b1` | 0.20007 ± 0.00694123 (W 0.0035407) | 0.859051 ± 0.0936706 (W 0.0349175) | 0.20942 ± 0.000165025 (W 0.0015208) | 🔵 faer-fork 4.29× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n96/b1` | 0.41306 ± 0.178978 (W 0.00544503) | 1.87583 ± 0.126447 (W 0.131593) | 0.646521 ± 0.000526783 (W 0.00202238) | 🔵 faer-fork 4.54× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n32/b1` | 0.020821 ± 2.08167e-05 (W 2.94958e-05) | 0.016261 ± 8.88819e-05 (W 2.88305e-05) | 0.022732 ± 0.000105057 (W 6.03424e-05) | 🔴 faer-fork 1.28× slower than `faer-upstream` | 🔵 faer-fork 1.09× faster than `lapack-mkl` |  |
| `solve/n32/b1 [api-inclusive]` | 0.024251 ± 2.25167e-05 (W 4.72038e-05) | 0.019031 ± 1.73205e-05 (W 4.60435e-05) | - | 🔴 faer-fork 1.27× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n64/b1` | 0.080674 ± 2.64575e-05 (W 0.000148088) | 0.068954 ± 9.78621e-05 (W 0.00112366) | 0.107866 ± 0.000355655 (W 0.00127202) | 🔴 faer-fork 1.17× slower than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` |  |
| `solve/n64/b1 [api-inclusive]` | 0.090794 ± 0.000408085 (W 0.000211091) | 0.079044 ± 0.00256652 (W 0.00180091) | - | 🔴 faer-fork 1.15× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n96/b1` | 0.214971 ± 0.00687978 (W 0.00592195) | 0.223111 ± 0.00212196 (W 0.00525561) | 0.264833 ± 0.000485922 (W 0.00154263) | · | 🔵 faer-fork 1.23× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n96/b1 [api-inclusive]` | 0.347067 ± 0.00799481 (W 0.00577516) | 0.246772 ± 0.0033367 (W 0.00988916) | - | 🔴 faer-fork 1.41× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n32/b1` | 0.351457 ± 0.000986234 (W 0.00260717) | 0.362567 ± 0.00127911 (W 0.0018138) | 0.43491 ± 0.00398494 (W 0.00400936) | · | 🔵 faer-fork 1.24× faster than `lapack-mkl` |  |
| `svd_thin/n32/b1 [api-inclusive]` | 0.344656 ± 0.00585993 (W 0.00392893) | 0.364337 ± 0.0018068 (W 0.00192258) | - | 🔵 faer-fork 1.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n64/b1` | 1.22784 ± 0.00671534 (W 0.00565548) | 1.55714 ± 0.00706958 (W 0.0139994) | 1.78176 ± 0.0372368 (W 0.00563091) | 🔵 faer-fork 1.27× faster than `faer-upstream` | 🔵 faer-fork 1.45× faster than `lapack-mkl` |  |
| `svd_thin/n64/b1 [api-inclusive]` | 1.24833 ± 0.00308147 (W 0.00685146) | 1.60636 ± 6.01672 (W 0.0338423) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n96/b1` | 2.51281 ± 0.0152657 (W 0.0075377) | 3.88244 ± 0.022544 (W 0.088551) | 3.60545 ± 0.0786047 (W 0.0132969) | 🔵 faer-fork 1.55× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  |
| `svd_thin/n96/b1 [api-inclusive]` | 2.55707 ± 0.0313111 (W 0.0184705) | 3.85776 ± 0.030388 (W 0.0301649) | - | 🔵 faer-fork 1.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n32/b1` | 0.099195 ± 0.000222981 (W 0.000142472) | 0.186099 ± 0.000228546 (W 0.0010879) | 0.128576 ± 7.2111e-05 (W 0.00125029) | 🔵 faer-fork 1.88× faster than `faer-upstream` | 🔵 faer-fork 1.30× faster than `lapack-mkl` |  |
| `svd_values/n32/b1 [api-inclusive]` | 0.099454 ± 0.00017003 (W 0.000135751) | 0.187649 ± 0.000464901 (W 0.00285479) | - | 🔵 faer-fork 1.89× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n64/b1` | 0.43037 ± 0.000778152 (W 0.00157745) | 0.755786 ± 5.56776e-05 (W 0.00132177) | 0.64295 ± 0.00146031 (W 0.00408473) | 🔵 faer-fork 1.76× faster than `faer-upstream` | 🔵 faer-fork 1.49× faster than `lapack-mkl` |  |
| `svd_values/n64/b1 [api-inclusive]` | 0.433261 ± 0.000305271 (W 0.00197104) | 0.756706 ± 0.000788606 (W 0.00155336) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n96/b1` | 1.07413 ± 0.0019507 (W 0.00244607) | 1.84254 ± 0.00519425 (W 0.00243214) | 1.76727 ± 0.00179984 (W 0.00509991) | 🔵 faer-fork 1.72× faster than `faer-upstream` | 🔵 faer-fork 1.65× faster than `lapack-mkl` |  |
| `svd_values/n96/b1 [api-inclusive]` | 1.07853 ± 0.00182644 (W 0.00134453) | 1.84286 ± 0.00426141 (W 0.00222464) | - | 🔵 faer-fork 1.71× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n32/b1` | 0.00265 ± 5.7735e-06 (W 1.51658e-05) | 0.00172 ± 5.7735e-06 (W 8.76356e-05) | - | 🔴 faer-fork 1.54× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n64/b1` | 0.006161 ± 6.08276e-06 (W 2.22778e-05) | 0.00418 ± 6.35085e-06 (W 2.32422e-05) | - | 🔴 faer-fork 1.47× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n96/b1` | 0.01029 ± 3.56417e-05 (W 2.28517e-05) | 0.00734 ± 3.27159e-05 (W 7.27207e-05) | - | 🔴 faer-fork 1.40× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |

Not applicable to this population's shapes and reported as skipped: `cholesky/32`, `cholesky/64`, `cholesky/96`, `eig/32`, `eig/64`, `eig/96`, `eigh/32`, `eigh/64`, `eigh/96`, `full_piv_lu/32`, `full_piv_lu/64`, `full_piv_lu/96`, `householder_apply/32`, `householder_apply/64`, `householder_apply/96`, `lu/32`, `lu/64`, `lu/96`, `qr/32`, `qr/64`, `qr/96`, `qr_factor/32`, `qr_factor/64`, `qr_factor/96`, `solve/32`, `solve/64`, `solve/96`, `svd_thin/32`, `svd_thin/64`, `svd_thin/96`, `svd_values/32`, `svd_values/64`, `svd_values/96`, `triangular_solve/32`, `triangular_solve/64`, `triangular_solve/96`, `upgrade_factor/32`, `upgrade_factor/64`, `upgrade_factor/96`.

## linalg-mid, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.084745 ± 0.00180577 (W 0.000169115) | 0.256202 ± 0.0557211 (W 0.026727) | - | 🔵 faer-fork 3.02× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.091864 ± 0.00220928 (W 0.000176953) | 0.140947 ± 2.56361 (W 0.0151471) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.377808 ± 0.0263091 (W 0.00336545) | 1.49933 ± 0.0178786 (W 0.135054) | - | 🔵 faer-fork 3.97× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.523375 ± 0.0440558 (W 0.00730305) | 0.738845 ± 0.332173 (W 0.0175224) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.11269 ± 0.216706 (W 0.00701891) | 5.23933 ± 16.0937 (W 0.329774) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 2.05878 ± 0.226222 (W 0.0131837) | 3.62291 ± 0.704931 (W 0.0861927) | - | 🔵 faer-fork 1.76× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1` | 1.25188 ± 0.00888833 (W 0.0500047) | 3.25492 ± 0.00385571 (W 0.0261175) | - | 🔵 faer-fork 2.60× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.2602 ± 0.0145062 (W 0.00625852) | 3.26031 ± 20.3221 (W 0.0170099) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1` | 4.16713 ± 0.0388691 (W 0.0127147) | 12.953 ± 0.604091 (W 0.589266) | - | 🔵 faer-fork 3.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 4.23278 ± 0.0376394 (W 0.0181032) | 10.8664 ± 0.180055 (W 0.0797313) | - | 🔵 faer-fork 2.57× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 21.677 ± 0.134893 (W 0.177557) | 101.791 ± 35.8148 (W 20.4377) | - | 🔵 faer-fork 4.70× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 21.9319 ± 0.161891 (W 0.219028) | 57.4155 ± 4.38945 (W 8.28679) | - | 🔵 faer-fork 2.62× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1` | 0.505884 ± 0.0133513 (W 0.00460819) | 0.448081 ± 0.000921515 (W 0.00163831) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.490043 ± 0.000652559 (W 0.00210011) | 0.454862 ± 0.00136597 (W 0.00116842) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.18961 ± 0.0118684 (W 0.0244783) | 4.26301 ± 0.0735872 (W 0.00478619) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.67606 ± 0.0177823 (W 0.00599009) | 3.87001 ± 0.0332323 (W 0.00653646) | - | 🔵 faer-fork 1.05× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 25.4761 ± 2.25012 (W 0.14128) | 36.1866 ± 0.168964 (W 0.283961) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1 [api-inclusive]` | 27.7843 ± 0.214833 (W 0.113081) | 32.8254 ± 0.0256287 (W 0.0670423) | - | 🔵 faer-fork 1.18× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.103405 ± 0.0285296 (W 0.000952166) | 0.521485 ± 0.0326143 (W 0.0427396) | - | 🔵 faer-fork 5.04× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.107845 ± 0.012182 (W 0.00144502) | 0.599348 ± 0.0561553 (W 0.0727699) | - | 🔵 faer-fork 5.56× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.522115 ± 0.0144193 (W 0.00794427) | 1.81982 ± 0.203883 (W 0.0896653) | - | 🔵 faer-fork 3.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.40377 ± 0.00730267 (W 0.00548396) | 2.14584 ± 0.00705064 (W 0.0531271) | - | 🔵 faer-fork 5.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.65798 ± 0.175355 (W 0.0378331) | 5.98262 ± 0.0445109 (W 0.0986414) | - | 🔵 faer-fork 3.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.44791 ± 0.0190155 (W 0.0120296) | 5.98396 ± 0.0480543 (W 0.11607) | - | 🔵 faer-fork 4.13× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n128/b1` | 0.179739 ± 0.00710998 (W 0.00185856) | 0.526915 ± 0.106257 (W 0.0249551) | - | 🔵 faer-fork 2.93× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.21906 ± 0.00260433 (W 0.0017711) | 0.289134 ± 5.13767 (W 0.0161154) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.726335 ± 0.0152843 (W 0.00417533) | 5.73194 ± 0.352145 (W 0.0931046) | - | 🔵 faer-fork 7.89× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 1.3574 ± 0.0300623 (W 0.0047514) | 1.78849 ± 18.8601 (W 0.050059) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.35452 ± 0.202771 (W 0.0131382) | 24.6531 ± 0.775143 (W 0.568707) | - | 🔵 faer-fork 10.47× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 5.31609 ± 0.077496 (W 0.014148) | 9.98792 ± 1.89191 (W 0.460234) | - | 🔵 faer-fork 1.88× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1` | 0.781857 ± 0.0156283 (W 0.00684327) | 3.96841 ± 0.192744 (W 0.0825189) | - | 🔵 faer-fork 5.08× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.946014 ± 0.0363338 (W 0.00574331) | 2.59153 ± 0.704099 (W 0.0976576) | - | 🔵 faer-fork 2.74× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.65054 ± 0.00289107 (W 0.00549893) | 14.7282 ± 0.372577 (W 1.1119) | - | 🔵 faer-fork 8.92× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.61275 ± 0.00394158 (W 0.0132059) | 13.3652 ± 3.10423 (W 0.708208) | - | 🔵 faer-fork 5.12× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 4.78592 ± 0.0243647 (W 0.0214955) | 63.0582 ± 1.34928 (W 0.947561) | - | 🔵 faer-fork 13.18× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 8.58061 ± 0.0413885 (W 0.053871) | 44.9503 ± 6.20236 (W 3.26844) | - | 🔵 faer-fork 5.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n128/b1` | 0.485653 ± 0.00159582 (W 0.00270577) | 2.64554 ± 0.205524 (W 0.0922747) | - | 🔵 faer-fork 5.45× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 1.24561 ± 0.012434 (W 0.00428835) | 12.0505 ± 0.36939 (W 0.331239) | - | 🔵 faer-fork 9.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 3.46559 ± 0.0263239 (W 0.00975374) | 46.4102 ± 4.33801 (W 3.95409) | - | 🔵 faer-fork 13.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1` | 0.165678 ± 0.00140379 (W 0.00871492) | 0.42469 ± 0.0396352 (W 0.0455913) | - | 🔵 faer-fork 2.56× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.304804 ± 0.00384316 (W 0.0111702) | 0.303364 ± 0.0117033 (W 0.00815457) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.83186 ± 0.00506487 (W 0.00302058) | 4.04746 ± 0.0391056 (W 0.107065) | - | 🔵 faer-fork 4.87× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n256/b1 [api-inclusive]` | 1.01162 ± 0.0331175 (W 0.00562629) | 1.68885 ± 0.0379692 (W 0.0493862) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.45767 ± 0.0364874 (W 0.0795888) | 19.704 ± 10.459 (W 0.165141) | - | 🔵 faer-fork 8.02× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 3.62162 ± 0.0512813 (W 0.0206397) | 9.18741 ± 1.09553 (W 0.603711) | - | 🔵 faer-fork 2.54× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1` | 3.10534 ± 0.0154564 (W 0.01152) | 4.98845 ± 0.681852 (W 0.117635) | - | 🔵 faer-fork 1.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 3.22056 ± 0.0607515 (W 0.0121058) | 4.20968 ± 0.0694241 (W 0.0593075) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 11.5745 ± 0.00942944 (W 0.00972896) | 50.2617 ± 9.74565 (W 8.47893) | - | 🔵 faer-fork 4.34× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 11.8179 ± 0.10284 (W 0.0152785) | 22.8942 ± 4.13855 (W 1.95596) | - | 🔵 faer-fork 1.94× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 52.1446 ± 0.159886 (W 0.208875) | 127.764 ± 0.836642 (W 5.05219) | - | 🔵 faer-fork 2.45× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 52.2927 ± 0.108944 (W 0.172468) | 131.304 ± 2.55104 (W 3.99998) | - | 🔵 faer-fork 2.51× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n128/b1` | 1.15551 ± 0.000640417 (W 0.00145412) | 2.64482 ± 0.00299141 (W 0.00477844) | - | 🔵 faer-fork 2.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n128/b1 [api-inclusive]` | 1.19273 ± 0.00238193 (W 0.00376873) | 2.68723 ± 0.182212 (W 0.0103784) | - | 🔵 faer-fork 2.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 6.38685 ± 0.0139449 (W 0.0213262) | 15.9699 ± 2.02094 (W 0.354079) | - | 🔵 faer-fork 2.50× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 6.46841 ± 0.00969619 (W 0.00987168) | 15.3127 ± 0.201694 (W 0.168942) | - | 🔵 faer-fork 2.37× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 32.1078 ± 0.300333 (W 0.302959) | 125.051 ± 19.0857 (W 43.591) | - | 🔵 faer-fork 3.89× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 33.5544 ± 1.08359 (W 0.163899) | 97.9327 ± 5.12046 (W 24.1721) | - | 🔵 faer-fork 2.92× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n128/b1` | 0.00889 ± 1.53948e-05 (W 3.00217e-05) | 0.006 ± 6.02771e-05 (W 3.25914e-05) | - | 🔴 faer-fork 1.48× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.022671 ± 9.57096e-05 (W 0.000108172) | 0.01694 ± 0.000132288 (W 7.40149e-05) | - | 🔴 faer-fork 1.34× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.057443 ± 0.000980658 (W 0.000134489) | 0.056773 ± 0.000990269 (W 0.000274148) | - | · | - | `*` one row has no measurement here |

## linalg-mid, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.072454 ± 0.00204967 (W 0.000199048) | 0.139327 ± 0.0146332 (W 0.012615) | 0.134546 ± 0.000244514 (W 0.00025946) | 🔵 faer-fork 1.92× faster than `faer-upstream` | 🔵 faer-fork 1.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.082774 ± 0.00028006 (W 9.63328e-05) | 0.115455 ± 0.0109867 (W 0.00770573) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.323135 ± 0.0107064 (W 0.00412153) | 0.690243 ± 0.0452583 (W 0.0676277) | 0.592158 ± 0.0148222 (W 0.0370458) | 🔵 faer-fork 2.14× faster than `faer-upstream` | 🔵 faer-fork 1.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n256/b1 [api-inclusive]` | 0.433661 ± 0.0114595 (W 0.00233574) | 0.767556 ± 0.13173 (W 0.0674095) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 1.20371 ± 0.0425641 (W 0.0111086) | 2.66835 ± 0.0122491 (W 0.033954) | 2.27759 ± 0.115729 (W 0.156657) | 🔵 faer-fork 2.22× faster than `faer-upstream` | 🔵 faer-fork 1.89× faster than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 1.7349 ± 0.108992 (W 0.00970172) | 5.38326 ± 1.93189 (W 0.898868) | - | 🔵 faer-fork 3.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1` | 1.22992 ± 0.00821343 (W 0.00677773) | 3.25386 ± 0.0324118 (W 0.0165723) | 2.35743 ± 0.0599093 (W 0.0627082) | 🔵 faer-fork 2.65× faster than `faer-upstream` | 🔵 faer-fork 1.92× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.26408 ± 0.00769721 (W 0.00553595) | 3.23933 ± 0.00751501 (W 0.0179441) | - | 🔵 faer-fork 2.56× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 3.89072 ± 0.00867243 (W 0.00660877) | 13.1724 ± 0.974537 (W 0.568633) | 8.08953 ± 0.0352953 (W 0.0641617) | 🔵 faer-fork 3.39× faster than `faer-upstream` | 🔵 faer-fork 2.08× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 3.97433 ± 0.0745462 (W 0.0112495) | 10.9564 ± 1.15106 (W 0.342764) | - | 🔵 faer-fork 2.76× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 20.801 ± 0.0303529 (W 0.183152) | 58.3237 ± 22.3575 (W 24.1115) | 23.0206 ± 0.160198 (W 0.074404) | 🔵 faer-fork 2.80× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n512/b1 [api-inclusive]` | 20.947 ± 0.107274 (W 0.109734) | 50.6691 ± 2.16443 (W 6.2324) | - | 🔵 faer-fork 2.42× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1` | 0.467102 ± 0.00162282 (W 0.00155415) | 0.440441 ± 0.000409512 (W 0.00180613) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 0.450342 ± 0.00241621 (W 0.00173034) | 0.42545 ± 0.00806357 (W 0.00189408) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 3.11093 ± 0.0198487 (W 0.0104195) | 3.83698 ± 0.0725562 (W 0.00541945) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 3.49418 ± 0.00950104 (W 0.0059455) | 3.73969 ± 0.11345 (W 0.00592545) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n512/b1` | 25.2219 ± 0.0579357 (W 0.177035) | 32.6322 ± 0.364699 (W 0.196803) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 27.4072 ± 0.128134 (W 0.134283) | 30.7531 ± 0.518602 (W 4.77661) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.110725 ± 0.0167762 (W 0.00188199) | 0.602289 ± 0.240417 (W 0.0570333) | - | 🔵 faer-fork 5.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.105735 ± 0.00199575 (W 0.00300644) | 0.655961 ± 0.0437777 (W 0.0673213) | - | 🔵 faer-fork 6.20× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.328165 ± 0.00653311 (W 0.00961045) | 2.27464 ± 0.0380367 (W 0.0259897) | - | 🔵 faer-fork 6.93× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.256032 ± 0.00331484 (W 0.00334912) | 2.23808 ± 0.0118069 (W 0.0518373) | - | 🔵 faer-fork 8.74× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 1.24917 ± 0.0280402 (W 0.0267486) | 6.17987 ± 0.0579612 (W 0.0857468) | - | 🔵 faer-fork 4.95× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 1.23565 ± 0.00446011 (W 0.0298497) | 6.14016 ± 0.0416491 (W 0.124711) | - | 🔵 faer-fork 4.97× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n128/b1` | 0.155528 ± 0.00213552 (W 0.00189317) | 0.419 ± 0.0317268 (W 0.0533655) | 0.195819 ± 0.000219621 (W 0.0018741) | 🔵 faer-fork 2.69× faster than `faer-upstream` | 🔵 faer-fork 1.26× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.188129 ± 0.00423322 (W 0.00764196) | 0.270383 ± 0.0120756 (W 0.017114) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 0.576378 ± 0.0103109 (W 0.00246707) | 3.04776 ± 0.0794131 (W 0.122341) | 1.05485 ± 0.0739065 (W 0.0135668) | 🔵 faer-fork 5.29× faster than `faer-upstream` | 🔵 faer-fork 1.83× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1 [api-inclusive]` | 1.17957 ± 0.0106822 (W 0.00801876) | 2.16294 ± 0.367342 (W 0.0931277) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 2.12472 ± 0.104935 (W 0.0346558) | 10.7637 ± 2.14177 (W 0.355088) | 4.43258 ± 0.196389 (W 0.120793) | 🔵 faer-fork 5.07× faster than `faer-upstream` | 🔵 faer-fork 2.09× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n512/b1 [api-inclusive]` | 4.70119 ± 4.5924 (W 0.0840294) | 7.46493 ± 4.85952 (W 0.77623) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1` | 0.647181 ± 0.006684 (W 0.00263612) | 3.43412 ± 0.143466 (W 0.0721303) | 0.452552 ± 0.00726585 (W 0.00593271) | 🔵 faer-fork 5.31× faster than `faer-upstream` | 🔴 faer-fork 1.43× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 0.857301 ± 0.0204756 (W 0.00428968) | 2.65626 ± 0.393735 (W 0.332318) | - | 🔵 faer-fork 3.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 1.39901 ± 0.00807083 (W 0.00462769) | 11.6208 ± 0.527452 (W 0.263938) | 2.01755 ± 0.150054 (W 0.0717747) | 🔵 faer-fork 8.31× faster than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n256/b1 [api-inclusive]` | 2.46408 ± 0.033072 (W 0.00965617) | 15.0983 ± 5.08725 (W 0.667452) | - | 🔵 faer-fork 6.13× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 3.98799 ± 0.0228393 (W 0.0393577) | 41.4721 ± 1.33277 (W 0.340476) | 6.50612 ± 0.38031 (W 0.265549) | 🔵 faer-fork 10.40× faster than `faer-upstream` | 🔵 faer-fork 1.63× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 7.83911 ± 0.00369791 (W 0.0499802) | 49.2769 ± 7.91432 (W 6.12397) | - | 🔵 faer-fork 6.29× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n128/b1` | 0.390139 ± 0.0242808 (W 0.00365004) | 2.43975 ± 0.177519 (W 0.126249) | 0.337466 ± 0.0122525 (W 0.00501349) | 🔵 faer-fork 6.25× faster than `faer-upstream` | 🔴 faer-fork 1.16× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n256/b1` | 1.16494 ± 0.0190853 (W 0.00485869) | 6.85407 ± 1.3328 (W 0.437056) | 1.67458 ± 0.155781 (W 0.0319682) | 🔵 faer-fork 5.88× faster than `faer-upstream` | 🔵 faer-fork 1.44× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 3.21525 ± 0.0443369 (W 0.0304821) | 27.4598 ± 0.132739 (W 1.68252) | 5.00347 ± 0.111552 (W 0.132287) | 🔵 faer-fork 8.54× faster than `faer-upstream` | 🔵 faer-fork 1.56× faster than `lapack-mkl` |  |
| `solve/n128/b1` | 0.172908 ± 0.0064745 (W 0.00236088) | 0.333405 ± 0.0450232 (W 0.0257791) | 0.19455 ± 0.0035612 (W 0.0020768) | 🔵 faer-fork 1.93× faster than `faer-upstream` | 🔵 faer-fork 1.13× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1 [api-inclusive]` | 0.269173 ± 0.00630483 (W 0.0124553) | 0.263502 ± 0.0113 (W 0.00993747) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 0.649181 ± 0.0128419 (W 0.00296005) | 2.56719 ± 0.083607 (W 0.0685665) | 1.20117 ± 0.0176856 (W 0.00909946) | 🔵 faer-fork 3.95× faster than `faer-upstream` | 🔵 faer-fork 1.85× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 0.826349 ± 0.0205925 (W 0.0046005) | 1.44921 ± 0.485827 (W 0.179207) | - | 🔵 faer-fork 1.75× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 2.14991 ± 0.0659465 (W 0.0263622) | 9.86786 ± 1.24889 (W 0.287712) | 6.25164 ± 0.998345 (W 0.054837) | 🔵 faer-fork 4.59× faster than `faer-upstream` | 🔵 faer-fork 2.91× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n512/b1 [api-inclusive]` | 2.95762 ± 0.107444 (W 0.0212653) | 5.41498 ± 0.170195 (W 0.237922) | - | 🔵 faer-fork 1.83× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1` | 3.05597 ± 0.109285 (W 0.0113642) | 4.62116 ± 0.0777905 (W 0.174804) | 4.32721 ± 0.0509847 (W 0.0350554) | 🔵 faer-fork 1.51× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 3.1331 ± 0.153539 (W 0.0101376) | 4.1481 ± 0.0767619 (W 0.0729767) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1` | 11.5112 ± 0.0062165 (W 0.0459474) | 33.4933 ± 2.28131 (W 3.17383) | 18.0784 ± 0.686198 (W 0.195348) | 🔵 faer-fork 2.91× faster than `faer-upstream` | 🔵 faer-fork 1.57× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 11.7136 ± 0.104249 (W 0.0435035) | 21.6796 ± 0.880129 (W 0.891892) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 49.8577 ± 1.02365 (W 0.187271) | 127.551 ± 1.32124 (W 12.1451) | 90.0568 ± 1.01222 (W 0.881872) | 🔵 faer-fork 2.56× faster than `faer-upstream` | 🔵 faer-fork 1.81× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 50.17 ± 0.46959 (W 0.590208) | 130.261 ± 13.38 (W 19.3348) | - | 🔵 faer-fork 2.60× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n128/b1` | 1.13145 ± 0.000564535 (W 0.00244491) | 2.57259 ± 0.00230831 (W 0.0037176) | 1.62155 ± 0.00979723 (W 0.00425147) | 🔵 faer-fork 2.27× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` |  |
| `svd_values/n128/b1 [api-inclusive]` | 1.16845 ± 0.00419329 (W 0.00266927) | 2.62776 ± 0.221056 (W 0.01026) | - | 🔵 faer-fork 2.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 6.1684 ± 0.0210727 (W 0.00894849) | 16.3449 ± 1.67633 (W 1.27726) | 8.67237 ± 0.10021 (W 0.0612394) | 🔵 faer-fork 2.65× faster than `faer-upstream` | 🔵 faer-fork 1.41× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 6.21897 ± 0.0418556 (W 0.0119551) | 15.1699 ± 0.0866191 (W 0.0321225) | - | 🔵 faer-fork 2.44× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 30.6772 ± 0.355606 (W 0.227706) | 174.248 ± 55.8274 (W 38.7775) | 45.2072 ± 0.622185 (W 1.8298) | 🔵 faer-fork 5.68× faster than `faer-upstream` | 🔵 faer-fork 1.47× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 30.1939 ± 0.306367 (W 0.346464) | 94.2766 ± 12.3618 (W 60.4426) | - | 🔵 faer-fork 3.12× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n128/b1` | 0.00787 ± 2.88675e-05 (W 3.76869e-05) | 0.00551 ± 2.64575e-05 (W 1.79778e-05) | - | 🔴 faer-fork 1.43× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.019881 ± 0.000109986 (W 7.00371e-05) | 0.015171 ± 0.000131493 (W 0.000100639) | - | 🔴 faer-fork 1.31× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n512/b1` | 0.055133 ± 0.000936008 (W 0.000326925) | 0.080754 ± 0.00945065 (W 0.00917192) | - | 🔵 faer-fork 1.46× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-mid, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.20924 ± 0.00236303 (W 0.00120842) | 0.431941 ± 0.0240486 (W 0.0135041) | - | 🔵 faer-fork 2.06× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.235662 ± 0.00139102 (W 0.0014663) | 0.261582 ± 0.00691796 (W 0.00697173) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n256/b1` | 0.787068 ± 0.0186496 (W 0.00574983) | 2.60901 ± 0.0646972 (W 0.163527) | - | 🔵 faer-fork 3.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n256/b1 [api-inclusive]` | 1.16125 ± 0.0421202 (W 0.012326) | 1.3509 ± 0.147493 (W 0.0358551) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.14672 ± 0.037652 (W 0.0106959) | 7.35187 ± 0.624888 (W 0.146353) | - | 🔵 faer-fork 3.42× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 3.74947 ± 0.040647 (W 0.0631676) | 5.91006 ± 0.397087 (W 0.221891) | - | 🔵 faer-fork 1.58× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1` | 1.88004 ± 0.000665462 (W 0.00775458) | 4.25988 ± 0.0335703 (W 0.119563) | - | 🔵 faer-fork 2.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n128/b1 [api-inclusive]` | 1.9194 ± 0.00584901 (W 0.0337881) | 4.23096 ± 0.00958509 (W 0.0368204) | - | 🔵 faer-fork 2.20× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 9.62796 ± 0.10897 (W 0.625963) | 18.2481 ± 0.293414 (W 0.341556) | - | 🔵 faer-fork 1.90× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n256/b1 [api-inclusive]` | 9.75346 ± 0.040625 (W 0.0346569) | 18.1654 ± 16.8255 (W 13.8662) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1` | 41.6498 ± 0.363952 (W 0.40796) | 78.1202 ± 2.00825 (W 6.16613) | - | 🔵 faer-fork 1.88× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n512/b1 [api-inclusive]` | 41.5571 ± 0.166221 (W 0.200958) | 77.1289 ± 0.260596 (W 3.97122) | - | 🔵 faer-fork 1.86× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1` | 1.08641 ± 0.0400961 (W 0.00481339) | 1.09745 ± 0.00380429 (W 0.00243854) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n128/b1 [api-inclusive]` | 1.26283 ± 0.0232085 (W 0.00414718) | 1.11734 ± 0.00756083 (W 0.00296906) | - | 🔴 faer-fork 1.13× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 7.57982 ± 0.0178807 (W 0.0375868) | 11.6338 ± 0.0536843 (W 0.01098) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 8.55868 ± 0.0673231 (W 0.0579688) | 11.4771 ± 0.0198753 (W 0.0156987) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 28.844 ± 0.0373507 (W 0.306386) | 47.4926 ± 0.409588 (W 0.382172) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 33.5797 ± 1.2342 (W 0.157521) | 44.4719 ± 0.0912318 (W 0.391902) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.200799 ± 0.0203299 (W 0.00260824) | 0.734325 ± 0.215067 (W 0.220601) | - | 🔵 faer-fork 3.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.200679 ± 0.001515 (W 0.00355385) | 1.00661 ± 0.0727341 (W 0.142338) | - | 🔵 faer-fork 5.02× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.939395 ± 0.113557 (W 0.0259846) | 3.05323 ± 0.422731 (W 0.421014) | - | 🔵 faer-fork 3.25× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.729695 ± 0.0436435 (W 0.0142034) | 3.40802 ± 0.0657319 (W 1.9469) | - | 🔵 faer-fork 4.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 3.48199 ± 0.0304908 (W 0.0315398) | 5.20175 ± 0.0396964 (W 0.106877) | - | 🔵 faer-fork 1.49× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 3.42952 ± 0.0450505 (W 0.0584553) | 5.19882 ± 0.0398393 (W 0.066148) | - | 🔵 faer-fork 1.52× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n128/b1` | 0.387658 ± 0.000928413 (W 0.00339578) | 0.908974 ± 3.74678 (W 0.0296905) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.674282 ± 0.00690667 (W 0.00480212) | 0.542226 ± 3.80358 (W 0.0226352) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.32531 ± 0.00296507 (W 0.00468741) | 7.36254 ± 0.649625 (W 0.0670603) | - | 🔵 faer-fork 5.56× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1 [api-inclusive]` | 2.56592 ± 0.104679 (W 0.00807661) | 3.10147 ± 0.15423 (W 0.0961821) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 4.49917 ± 0.076801 (W 0.0065979) | 24.2177 ± 0.571467 (W 1.30317) | - | 🔵 faer-fork 5.38× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n512/b1 [api-inclusive]` | 10.2065 ± 0.168424 (W 0.498332) | 11.5113 ± 0.888965 (W 0.221307) | - | 🔵 faer-fork 1.13× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1` | 1.16662 ± 0.00140204 (W 0.00741696) | 5.73299 ± 0.136214 (W 0.201529) | - | 🔵 faer-fork 4.91× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n128/b1 [api-inclusive]` | 1.52777 ± 0.0290181 (W 0.0100851) | 5.84639 ± 1.37914 (W 0.160281) | - | 🔵 faer-fork 3.83× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 2.77456 ± 0.00794716 (W 0.0307518) | 20.6205 ± 0.456541 (W 0.500633) | - | 🔵 faer-fork 7.43× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n256/b1 [api-inclusive]` | 4.55217 ± 0.029281 (W 0.0227247) | 20.9397 ± 3.11887 (W 2.10011) | - | 🔵 faer-fork 4.60× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 9.02701 ± 0.0658482 (W 0.0389268) | 56.2735 ± 1.19229 (W 0.858651) | - | 🔵 faer-fork 6.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/n512/b1 [api-inclusive]` | 16.7035 ± 0.07526 (W 0.120707) | 60.3295 ± 3.2813 (W 2.25409) | - | 🔵 faer-fork 3.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n128/b1` | 0.728564 ± 0.0234174 (W 0.0095189) | 3.32725 ± 0.391725 (W 0.199987) | - | 🔵 faer-fork 4.57× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n256/b1` | 2.13724 ± 0.0556184 (W 0.00878249) | 9.69645 ± 0.475354 (W 0.159152) | - | 🔵 faer-fork 4.54× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n512/b1` | 6.26548 ± 0.029372 (W 0.016928) | 53.4418 ± 4.78628 (W 6.08082) | - | 🔵 faer-fork 8.53× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n128/b1` | 0.356417 ± 0.00273233 (W 0.00334037) | 0.590508 ± 0.00658581 (W 0.0108073) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n128/b1 [api-inclusive]` | 0.697733 ± 0.0132231 (W 0.00695319) | 0.523905 ± 0.0012984 (W 0.0101548) | - | 🔴 faer-fork 1.33× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `solve/n256/b1` | 1.43913 ± 0.0522692 (W 0.0107554) | 7.37225 ± 0.536083 (W 0.128714) | - | 🔵 faer-fork 5.12× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1 [api-inclusive]` | 1.72418 ± 0.0830991 (W 0.00729626) | 3.00503 ± 0.0597351 (W 0.0473298) | - | 🔵 faer-fork 1.74× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 4.58054 ± 0.134711 (W 4.05383) | 23.5615 ± 0.377754 (W 0.399151) | - | 🔵 faer-fork 5.14× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 6.95795 ± 0.148666 (W 0.0502949) | 11.5488 ± 0.138263 (W 0.366931) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n128/b1` | 4.79584 ± 0.0341546 (W 0.0270682) | 6.57522 ± 0.454461 (W 0.15557) | - | 🔵 faer-fork 1.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 4.92396 ± 0.00680875 (W 0.0145432) | 6.33524 ± 0.0882401 (W 0.130649) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 20.7099 ± 0.0398936 (W 0.058049) | 41.5783 ± 5.01529 (W 4.38631) | - | 🔵 faer-fork 2.01× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 20.8819 ± 0.221864 (W 0.0392417) | 37.1117 ± 0.740229 (W 2.66451) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1` | 88.6822 ± 0.567664 (W 0.418398) | 140.687 ± 3.107 (W 31.8272) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n512/b1 [api-inclusive]` | 89.4163 ± 0.181147 (W 0.318608) | 147.216 ± 3.26981 (W 4.57581) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n128/b1` | 2.58255 ± 0.0750873 (W 0.00952507) | 4.20362 ± 0.0496285 (W 0.0380108) | - | 🔵 faer-fork 1.63× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n128/b1 [api-inclusive]` | 2.57339 ± 0.165656 (W 0.00665433) | 5.60758 ± 0.813848 (W 0.0173893) | - | 🔵 faer-fork 2.18× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 12.1774 ± 0.0950992 (W 0.0260849) | 27.1526 ± 0.818339 (W 0.544014) | - | 🔵 faer-fork 2.23× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 12.2876 ± 0.216428 (W 0.0509807) | 27.0454 ± 0.00855433 (W 0.196858) | - | 🔵 faer-fork 2.20× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n512/b1` | 61.4082 ± 3.14512 (W 0.981308) | 101.289 ± 0.644644 (W 10.5356) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 58.2398 ± 2.28812 (W 0.582348) | 103.832 ± 0.582043 (W 5.39679) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n128/b1` | 0.016591 ± 0.000140678 (W 0.000100584) | 0.01279 ± 0.000296238 (W 0.000115816) | - | 🔴 faer-fork 1.30× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.041491 ± 2.28108e-05 (W 6.89202e-05) | 0.042292 ± 4.16333e-05 (W 0.000498829) | - | · | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.101935 ± 0.000685006 (W 0.000852332) | 0.106605 ± 0.000387341 (W 0.00172877) | - | · | - | `*` one row has no measurement here |

## linalg-mid, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `cholesky/n128/b1` | 0.193139 ± 0.00103597 (W 0.00161601) | 0.254912 ± 0.018944 (W 0.0112921) | 0.610369 ± 0.00250714 (W 0.00299943) | 🔵 faer-fork 1.32× faster than `faer-upstream` | 🔵 faer-fork 3.16× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n128/b1 [api-inclusive]` | 0.2142 ± 0.000938643 (W 0.00168522) | 0.234921 ± 0.00181662 (W 0.0127566) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `cholesky/n256/b1` | 0.781357 ± 0.00214817 (W 0.00960083) | 1.44154 ± 0.037549 (W 0.0292522) | 0.875061 ± 0.0174098 (W 0.0265494) | 🔵 faer-fork 1.84× faster than `faer-upstream` | 🔵 faer-fork 1.12× faster than `lapack-mkl` |  |
| `cholesky/n256/b1 [api-inclusive]` | 1.00695 ± 0.0395926 (W 0.00682352) | 1.47623 ± 0.471744 (W 0.125539) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n512/b1` | 2.48669 ± 0.0127803 (W 0.0316971) | 4.8308 ± 0.773895 (W 0.16392) | 2.42495 ± 0.0336813 (W 0.0950691) | 🔵 faer-fork 1.94× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n512/b1 [api-inclusive]` | 3.48749 ± 0.0531186 (W 0.0197329) | 6.17608 ± 3.36486 (W 1.06053) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n128/b1` | 1.81578 ± 0.00769296 (W 0.0191654) | 4.28155 ± 0.0378396 (W 0.0250452) | 3.5118 ± 0.0202909 (W 0.0391714) | 🔵 faer-fork 2.36× faster than `faer-upstream` | 🔵 faer-fork 1.93× faster than `lapack-mkl` |  |
| `eigh/n128/b1 [api-inclusive]` | 1.85495 ± 0.00893942 (W 0.0237032) | 4.21196 ± 0.0313094 (W 0.0437167) | - | 🔵 faer-fork 2.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n256/b1` | 9.43209 ± 0.173473 (W 0.19756) | 18.6666 ± 0.0872077 (W 0.235024) | 20.1847 ± 0.548065 (W 0.0829411) | 🔵 faer-fork 1.98× faster than `faer-upstream` | 🔵 faer-fork 2.14× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n256/b1 [api-inclusive]` | 9.49188 ± 0.0139292 (W 0.0344439) | 17.5429 ± 0.204391 (W 0.102129) | - | 🔵 faer-fork 1.85× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `eigh/n512/b1` | 40.5761 ± 0.175541 (W 0.797011) | 78.7983 ± 1.00174 (W 18.271) | 84.7687 ± 0.335797 (W 0.588345) | 🔵 faer-fork 1.94× faster than `faer-upstream` | 🔵 faer-fork 2.09× faster than `lapack-mkl` |  |
| `eigh/n512/b1 [api-inclusive]` | 40.3937 ± 0.229068 (W 0.382838) | 76.5188 ± 0.283621 (W 13.0053) | - | 🔵 faer-fork 1.89× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1` | 0.989467 ± 0.00940165 (W 0.00423982) | 1.07066 ± 0.00700631 (W 0.00188021) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n128/b1 [api-inclusive]` | 1.18907 ± 0.00277364 (W 0.00523919) | 1.08248 ± 0.00753112 (W 0.00239562) | - | 🔴 faer-fork 1.10× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1` | 7.40458 ± 0.0335737 (W 0.0646247) | 10.9007 ± 0.032053 (W 0.017747) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n256/b1 [api-inclusive]` | 8.33465 ± 0.0904756 (W 0.117892) | 10.7552 ± 0.0228953 (W 0.0117016) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1` | 28.5817 ± 0.0409672 (W 0.146111) | 44.225 ± 0.163618 (W 0.283124) | - | 🔵 faer-fork 1.55× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/n512/b1 [api-inclusive]` | 32.5821 ± 0.254798 (W 0.0567775) | 41.6596 ± 0.0814148 (W 0.293246) | - | 🔵 faer-fork 1.28× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n128/b1 [block(basis=128,target=128)]` | 0.192829 ± 0.00608707 (W 0.00378715) | 0.974757 ± 0.123572 (W 0.17241) | - | 🔵 faer-fork 5.06× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n128/b1 [sequence(basis=128,target=128)]` | 0.166888 ± 0.00765406 (W 0.00325668) | 1.01569 ± 0.105053 (W 0.098929) | - | 🔵 faer-fork 6.09× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [block(basis=256,target=256)]` | 0.549326 ± 0.0196368 (W 0.170075) | 3.53272 ± 0.0195215 (W 0.0788562) | - | 🔵 faer-fork 6.43× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n256/b1 [sequence(basis=256,target=256)]` | 0.510774 ± 0.00348536 (W 0.00605767) | 3.54625 ± 0.0122833 (W 0.202547) | - | 🔵 faer-fork 6.94× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [block(basis=512,target=512)]` | 2.8763 ± 0.0253906 (W 0.04133) | 5.14823 ± 0.0596746 (W 0.094641) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/n512/b1 [sequence(basis=512,target=512)]` | 2.86652 ± 0.0416196 (W 0.0328788) | 5.27147 ± 0.0640517 (W 0.114311) | - | 🔵 faer-fork 1.84× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/n128/b1` | 0.360677 ± 0.00534487 (W 0.00251538) | 0.503934 ± 0.0378544 (W 0.00746719) | 0.604709 ± 0.00090835 (W 0.00246851) | 🔵 faer-fork 1.40× faster than `faer-upstream` | 🔵 faer-fork 1.68× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n128/b1 [api-inclusive]` | 0.62807 ± 0.00348329 (W 0.00693728) | 0.493593 ± 3.75526 (W 0.00695922) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n256/b1` | 1.21633 ± 0.045992 (W 0.00611627) | 5.4597 ± 0.732253 (W 0.0885491) | 2.28794 ± 0.0635163 (W 0.0448596) | 🔵 faer-fork 4.49× faster than `faer-upstream` | 🔵 faer-fork 1.88× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n256/b1 [api-inclusive]` | 2.39043 ± 0.0902598 (W 0.0192265) | 2.54865 ± 0.0776143 (W 0.0491519) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n512/b1` | 3.98183 ± 0.0390114 (W 0.0128359) | 16.6681 ± 0.513394 (W 1.1591) | 7.16234 ± 0.216226 (W 0.273529) | 🔵 faer-fork 4.19× faster than `faer-upstream` | 🔵 faer-fork 1.80× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/n512/b1 [api-inclusive]` | 9.28703 ± 0.0427162 (W 0.0299394) | 10.8582 ± 1.40183 (W 0.465585) | - | 🔵 faer-fork 1.17× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n128/b1` | 1.01713 ± 0.0319592 (W 0.0103692) | 4.91427 ± 0.106909 (W 0.164819) | 0.780047 ± 0.0114197 (W 0.00539532) | 🔵 faer-fork 4.83× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n128/b1 [api-inclusive]` | 1.50465 ± 0.0306141 (W 0.0100316) | 4.74371 ± 0.957562 (W 0.228974) | - | 🔵 faer-fork 3.15× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n256/b1` | 2.34368 ± 0.0153428 (W 0.00900335) | 17.9383 ± 0.58863 (W 0.581138) | 3.83222 ± 0.067687 (W 0.0380759) | 🔵 faer-fork 7.65× faster than `faer-upstream` | 🔵 faer-fork 1.64× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n256/b1 [api-inclusive]` | 4.37225 ± 0.011988 (W 0.0143319) | 19.6417 ± 4.3602 (W 2.57281) | - | 🔵 faer-fork 4.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n512/b1` | 9.04018 ± 0.104723 (W 0.0676032) | 45.35 ± 1.83435 (W 0.982601) | 12.3318 ± 0.0879338 (W 0.0954687) | 🔵 faer-fork 5.02× faster than `faer-upstream` | 🔵 faer-fork 1.36× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n512/b1 [api-inclusive]` | 15.6389 ± 0.0333802 (W 0.0634542) | 54.6435 ± 3.18854 (W 5.64578) | - | 🔵 faer-fork 3.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n128/b1` | 0.63108 ± 0.0108249 (W 0.00484407) | 2.92802 ± 0.0926762 (W 0.292726) | 0.536576 ± 0.0215445 (W 0.00655151) | 🔵 faer-fork 4.64× faster than `faer-upstream` | 🔴 faer-fork 1.18× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n256/b1` | 1.9797 ± 0.0133277 (W 0.00521606) | 11.5025 ± 1.88304 (W 1.09854) | 2.81997 ± 0.189641 (W 0.0954494) | 🔵 faer-fork 5.81× faster than `faer-upstream` | 🔵 faer-fork 1.42× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n512/b1` | 5.90618 ± 0.0566279 (W 0.168634) | 41.7902 ± 10.9239 (W 3.72665) | 9.32126 ± 0.48023 (W 0.0945395) | 🔵 faer-fork 7.08× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n128/b1` | 0.387329 ± 0.00157931 (W 0.00362374) | 0.455361 ± 0.0100915 (W 0.0106376) | 0.565117 ± 0.000185831 (W 0.00218846) | 🔵 faer-fork 1.18× faster than `faer-upstream` | 🔵 faer-fork 1.46× faster than `lapack-mkl` |  |
| `solve/n128/b1 [api-inclusive]` | 0.654171 ± 0.00496603 (W 0.00743983) | 0.477922 ± 0.026248 (W 0.00576082) | - | 🔴 faer-fork 1.37× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n256/b1` | 1.25595 ± 0.00256636 (W 0.0691896) | 5.00198 ± 0.0806654 (W 0.152596) | 2.03402 ± 0.201039 (W 0.0476396) | 🔵 faer-fork 3.98× faster than `faer-upstream` | 🔵 faer-fork 1.62× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n256/b1 [api-inclusive]` | 1.58131 ± 0.0746862 (W 0.00541288) | 2.52843 ± 0.177409 (W 0.0383933) | - | 🔵 faer-fork 1.60× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `solve/n512/b1` | 4.09865 ± 0.0563945 (W 0.0235717) | 16.6074 ± 0.265459 (W 0.223896) | 8.05208 ± 0.525806 (W 0.362264) | 🔵 faer-fork 4.05× faster than `faer-upstream` | 🔵 faer-fork 1.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n512/b1 [api-inclusive]` | 6.16089 ± 0.169525 (W 0.054106) | 9.98065 ± 0.553512 (W 0.409426) | - | 🔵 faer-fork 1.62× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n128/b1` | 4.83878 ± 0.0294537 (W 0.0255193) | 6.41281 ± 0.419432 (W 0.107088) | 8.68893 ± 0.51105 (W 0.217852) | 🔵 faer-fork 1.33× faster than `faer-upstream` | 🔵 faer-fork 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n128/b1 [api-inclusive]` | 5.0266 ± 0.101416 (W 0.0258127) | 6.36929 ± 0.0790372 (W 0.118231) | - | 🔵 faer-fork 1.27× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/n256/b1` | 20.316 ± 0.0480302 (W 0.0360521) | 42.4053 ± 3.33867 (W 1.68581) | 32.4394 ± 0.431819 (W 0.433771) | 🔵 faer-fork 2.09× faster than `faer-upstream` | 🔵 faer-fork 1.60× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n256/b1 [api-inclusive]` | 20.4072 ± 0.0499277 (W 0.306204) | 34.8048 ± 1.67084 (W 0.804659) | - | 🔵 faer-fork 1.71× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n512/b1` | 86.9409 ± 0.286508 (W 0.548064) | 138.502 ± 1.96967 (W 2.15979) | 137.763 ± 1.68156 (W 1.40045) | 🔵 faer-fork 1.59× faster than `faer-upstream` | 🔵 faer-fork 1.58× faster than `lapack-mkl` |  |
| `svd_thin/n512/b1 [api-inclusive]` | 87.393 ± 0.680296 (W 0.643327) | 140.601 ± 0.522039 (W 6.13506) | - | 🔵 faer-fork 1.61× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/n128/b1` | 2.55716 ± 0.130927 (W 0.0121405) | 4.15317 ± 0.046908 (W 0.0360117) | 4.96005 ± 0.737673 (W 0.0578534) | 🔵 faer-fork 1.62× faster than `faer-upstream` | 🔵 faer-fork 1.94× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n128/b1 [api-inclusive]` | 2.54664 ± 0.245788 (W 0.00585315) | 4.15587 ± 0.0336122 (W 0.0422298) | - | 🔵 faer-fork 1.63× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n256/b1` | 11.6215 ± 0.0721314 (W 0.0376036) | 26.5991 ± 4.0504 (W 0.494891) | 21.6209 ± 0.423089 (W 0.351515) | 🔵 faer-fork 2.29× faster than `faer-upstream` | 🔵 faer-fork 1.86× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n256/b1 [api-inclusive]` | 11.8785 ± 1.73888 (W 0.033487) | 26.3747 ± 0.0621417 (W 0.138886) | - | 🔵 faer-fork 2.22× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n512/b1` | 56.3651 ± 0.294232 (W 0.124996) | 100.396 ± 3.45307 (W 21.4852) | 85.3211 ± 1.23202 (W 1.79097) | 🔵 faer-fork 1.78× faster than `faer-upstream` | 🔵 faer-fork 1.51× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n512/b1 [api-inclusive]` | 56.4663 ± 0.298232 (W 0.316663) | 101.327 ± 1.6595 (W 37.0831) | - | 🔵 faer-fork 1.79× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n128/b1` | 0.015061 ± 0.0001 (W 3.06301e-05) | 0.010911 ± 2.64575e-05 (W 6.14109e-05) | - | 🔴 faer-fork 1.38× slower than `faer-upstream` | - | `*` one row has no measurement here; dispatch-dominated (row under 20 us) |
| `triangular_solve/n256/b1` | 0.039102 ± 0.000338246 (W 0.000268932) | 0.037002 ± 0.000221133 (W 0.000229574) | - | 🔴 faer-fork 1.06× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `triangular_solve/n512/b1` | 0.167638 ± 0.00304273 (W 0.00914728) | 0.175918 ± 0.00541033 (W 0.01923) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/128`, `cholesky/256`, `cholesky/512`, `eig/128`, `eig/256`, `eig/512`, `eigh/128`, `eigh/256`, `eigh/512`, `full_piv_lu/128`, `full_piv_lu/256`, `full_piv_lu/512`, `householder_apply/128`, `householder_apply/256`, `householder_apply/512`, `lu/128`, `lu/256`, `lu/512`, `qr/128`, `qr/256`, `qr/512`, `qr_factor/128`, `qr_factor/256`, `qr_factor/512`, `solve/128`, `solve/256`, `solve/512`, `svd_thin/128`, `svd_thin/256`, `svd_thin/512`, `svd_values/128`, `svd_values/256`, `svd_values/512`, `triangular_solve/128`, `triangular_solve/256`, `triangular_solve/512`, `upgrade_factor/128`, `upgrade_factor/256`, `upgrade_factor/512`.

## linalg-tall, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.1536 ± 0.104301 (W 0.00635668) | 1.8355 ± 0.0169259 (W 0.00348993) | - | 🔵 faer-fork 1.59× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.20003 ± 0.0634364 (W 0.0105862) | 1.2865 ± 0.00407137 (W 0.0030628) | - | 🔵 faer-fork 1.07× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1` | 16.769 ± 0.105525 (W 0.0960567) | 47.5412 ± 0.0353664 (W 0.253237) | - | 🔵 faer-fork 2.84× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 21.3511 ± 1.08625 (W 0.0702047) | 36.0001 ± 1.47281 (W 1.30178) | - | 🔵 faer-fork 1.69× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.241711 ± 0.0951394 (W 0.0051975) | 0.748146 ± 0.289064 (W 0.0289113) | - | 🔵 faer-fork 3.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.243601 ± 0.10288 (W 0.00669188) | 0.754036 ± 0.0632125 (W 0.0656383) | - | 🔵 faer-fork 3.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.82123 ± 0.0182141 (W 0.0744724) | 4.2017 ± 0.113452 (W 0.219143) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.79362 ± 0.0338442 (W 0.121934) | 4.25052 ± 0.0460436 (W 0.315597) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/1024x64/b1` | 0.496833 ± 0.0700832 (W 0.00314095) | 2.74898 ± 0.697545 (W 0.0600919) | - | 🔵 faer-fork 5.53× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.558427 ± 0.00342877 (W 0.00345109) | 0.83291 ± 0.0238234 (W 0.0104457) | - | 🔵 faer-fork 1.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 6.62181 ± 0.0202179 (W 0.0269531) | 54.64 ± 0.846496 (W 0.303383) | - | 🔵 faer-fork 8.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 11.6135 ± 0.158474 (W 0.150128) | 14.2643 ± 0.168396 (W 0.0662544) | - | 🔵 faer-fork 1.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.40458 ± 0.254625 (W 0.0120663) | 12.1971 ± 0.484647 (W 0.62205) | - | 🔵 faer-fork 8.68× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 1.84807 ± 0.354472 (W 0.0073703) | 10.8964 ± 0.969914 (W 0.786328) | - | 🔵 faer-fork 5.90× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 18.4782 ± 0.0217914 (W 0.0659651) | 195.697 ± 2.66445 (W 5.23994) | - | 🔵 faer-fork 10.59× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/4096x256/b1 [api-inclusive]` | 31.2727 ± 0.756174 (W 0.674686) | 126.355 ± 2.49482 (W 6.40673) | - | 🔵 faer-fork 4.04× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr_factor/1024x64/b1` | 0.991837 ± 0.278767 (W 0.00457604) | 9.63204 ± 3.04066 (W 1.21624) | - | 🔵 faer-fork 9.71× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 13.4831 ± 0.136367 (W 0.213012) | 187.958 ± 2.91714 (W 30.275) | - | 🔵 faer-fork 13.94× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1` | 2.44373 ± 0.0602462 (W 0.00266028) | 12.0122 ± 0.851286 (W 0.367895) | - | 🔵 faer-fork 4.92× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.66947 ± 0.177266 (W 0.0579213) | 11.9809 ± 0.469688 (W 0.423437) | - | 🔵 faer-fork 4.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 35.3646 ± 0.361026 (W 0.644034) | 143.571 ± 0.828717 (W 8.18908) | - | 🔵 faer-fork 4.06× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 36.7126 ± 0.556546 (W 0.467054) | 145.556 ± 2.03378 (W 13.6991) | - | 🔵 faer-fork 3.96× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1` | 1.51508 ± 0.0341451 (W 0.00327907) | 10.4399 ± 0.844168 (W 0.407464) | - | 🔵 faer-fork 6.89× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.57464 ± 0.137835 (W 0.00404962) | 7.81231 ± 0.807359 (W 0.575454) | - | 🔵 faer-fork 4.96× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 28.1375 ± 1.12002 (W 0.787624) | 112.327 ± 0.71915 (W 2.42839) | - | 🔵 faer-fork 3.99× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 29.6473 ± 1.54344 (W 0.963364) | 109.404 ± 0.608534 (W 1.94374) | - | 🔵 faer-fork 3.69× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-tall, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 0.999068 ± 0.0128283 (W 0.00502595) | 1.24867 ± 0.00309014 (W 0.00344205) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.07698 ± 0.0125505 (W 0.00384133) | 1.16803 ± 0.00570038 (W 0.0027656) | - | 🔵 faer-fork 1.08× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 15.1126 ± 0.12922 (W 0.0445498) | 30.9687 ± 0.888702 (W 1.67243) | - | 🔵 faer-fork 2.05× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 18.6267 ± 1.49418 (W 0.229441) | 32.9542 ± 0.54848 (W 1.25246) | - | 🔵 faer-fork 1.77× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.510995 ± 0.00550329 (W 0.00697564) | 0.880622 ± 0.235761 (W 0.135092) | - | 🔵 faer-fork 1.72× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.338456 ± 0.0562681 (W 0.00324118) | 0.921074 ± 0.0137285 (W 0.0742806) | - | 🔵 faer-fork 2.72× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 3.61129 ± 0.0398668 (W 0.0623613) | 4.88125 ± 0.135015 (W 0.295327) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 3.65142 ± 0.0408196 (W 0.0255712) | 4.82023 ± 0.14771 (W 0.158685) | - | 🔵 faer-fork 1.32× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1` | 0.330986 ± 0.00242269 (W 0.00372099) | 1.17304 ± 0.236329 (W 0.0234996) | 0.318705 ± 0.00396065 (W 0.00297551) | 🔵 faer-fork 3.54× faster than `faer-upstream` | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.41167 ± 0.00550057 (W 0.00411146) | 0.699623 ± 0.0616493 (W 0.016995) | - | 🔵 faer-fork 1.70× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 5.20547 ± 0.015234 (W 0.0448619) | 8.06969 ± 0.118536 (W 0.071166) | 4.0673 ± 0.0886648 (W 0.0888492) | 🔵 faer-fork 1.55× faster than `faer-upstream` | 🔴 faer-fork 1.28× slower than `lapack-mkl` |  |
| `lu/4096x256/b1 [api-inclusive]` | 7.80019 ± 0.017512 (W 0.0180531) | 10.2174 ± 0.110537 (W 0.0930211) | - | 🔵 faer-fork 1.31× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 1.07765 ± 0.164494 (W 0.00467836) | 8.4436 ± 0.682436 (W 0.320289) | 0.789637 ± 0.120936 (W 0.0142111) | 🔵 faer-fork 7.84× faster than `faer-upstream` | 🔴 faer-fork 1.36× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 2.36844 ± 0.512245 (W 0.010315) | 10.4448 ± 0.655253 (W 1.40771) | - | 🔵 faer-fork 4.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 17.7978 ± 0.684913 (W 0.601306) | 108.744 ± 3.34903 (W 3.93092) | 22.6835 ± 1.3733 (W 1.4416) | 🔵 faer-fork 6.11× faster than `faer-upstream` | 🔵 faer-fork 1.27× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 26.3111 ± 0.189291 (W 0.350248) | 129.88 ± 4.46355 (W 3.09152) | - | 🔵 faer-fork 4.94× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/1024x64/b1` | 0.927934 ± 0.321676 (W 0.00216718) | 8.32966 ± 2.21702 (W 0.456203) | 0.63139 ± 0.0465185 (W 0.0136478) | 🔵 faer-fork 8.98× faster than `faer-upstream` | 🔴 faer-fork 1.47× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/4096x256/b1` | 14.0758 ± 0.404244 (W 0.57224) | 91.3521 ± 2.28447 (W 2.39346) | 18.0325 ± 0.244596 (W 0.436954) | 🔵 faer-fork 6.49× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/1024x64/b1` | 2.40363 ± 0.0990829 (W 0.00846759) | 11.8789 ± 0.499724 (W 0.286567) | 5.19441 ± 0.432058 (W 0.0429136) | 🔵 faer-fork 4.94× faster than `faer-upstream` | 🔵 faer-fork 2.16× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 2.80082 ± 0.132488 (W 0.00510464) | 12.2189 ± 1.15429 (W 0.966986) | - | 🔵 faer-fork 4.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 33.1763 ± 0.31425 (W 0.252133) | 150.051 ± 4.2063 (W 5.27649) | 64.3702 ± 0.911642 (W 2.39321) | 🔵 faer-fork 4.52× faster than `faer-upstream` | 🔵 faer-fork 1.94× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 34.0659 ± 0.295706 (W 0.319193) | 148.197 ± 3.37799 (W 5.07545) | - | 🔵 faer-fork 4.35× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1` | 1.50581 ± 0.0747489 (W 0.00397318) | 9.86169 ± 0.247356 (W 0.294087) | 1.28917 ± 0.0896979 (W 0.00805521) | 🔵 faer-fork 6.55× faster than `faer-upstream` | 🔴 faer-fork 1.17× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 1.58675 ± 0.178288 (W 0.00351399) | 8.24317 ± 0.306594 (W 0.536546) | - | 🔵 faer-fork 5.20× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 29.0044 ± 1.18563 (W 0.836927) | 112.129 ± 3.6279 (W 1.36887) | 31.8626 ± 0.573149 (W 0.577614) | 🔵 faer-fork 3.87× faster than `faer-upstream` | 🔵 faer-fork 1.10× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 25.4744 ± 0.790493 (W 0.71779) | 110.415 ± 1.39444 (W 2.57681) | - | 🔵 faer-fork 4.33× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-tall, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.89038 ± 0.0793215 (W 0.00866485) | 3.36564 ± 0.124255 (W 0.00573559) | - | 🔵 faer-fork 1.78× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.94758 ± 0.0115095 (W 0.00466457) | 2.69357 ± 0.0179799 (W 0.00862125) | - | 🔵 faer-fork 1.38× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 23.3688 ± 1.13893 (W 1.33428) | 112.099 ± 1.06239 (W 0.396316) | - | 🔵 faer-fork 4.80× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 49.6372 ± 0.988857 (W 4.32075) | 56.6354 ± 2.21909 (W 5.5097) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.379978 ± 0.20452 (W 0.00863292) | 1.11546 ± 0.078459 (W 0.0878082) | - | 🔵 faer-fork 2.94× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.382298 ± 0.0791313 (W 0.0048502) | 1.30495 ± 0.0162492 (W 0.0567638) | - | 🔵 faer-fork 3.41× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 8.69059 ± 0.0951005 (W 0.168291) | 8.0604 ± 0.0690223 (W 1.01765) | - | 🔴 faer-fork 1.08× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 8.65447 ± 0.0690361 (W 0.0846568) | 7.90878 ± 0.0526948 (W 0.063951) | - | 🔴 faer-fork 1.09× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/1024x64/b1` | 1.00911 ± 0.0273657 (W 0.00428595) | 2.65459 ± 0.510339 (W 0.0916235) | - | 🔵 faer-fork 2.63× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 1.05062 ± 0.00531342 (W 0.00266072) | 1.21131 ± 0.0113597 (W 0.0177194) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/4096x256/b1` | 11.7459 ± 0.0449789 (W 0.0599944) | 90.8133 ± 0.361946 (W 0.12694) | - | 🔵 faer-fork 7.73× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/4096x256/b1 [api-inclusive]` | 23.6214 ± 0.62893 (W 0.0657052) | 27.2261 ± 0.153512 (W 0.0963515) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1` | 2.60192 ± 0.11006 (W 0.0225338) | 13.9478 ± 2.68707 (W 2.0059) | - | 🔵 faer-fork 5.36× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 3.52058 ± 0.153865 (W 0.0136069) | 8.66295 ± 0.167981 (W 0.747243) | - | 🔵 faer-fork 2.46× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 41.5228 ± 0.769176 (W 0.971819) | 200.953 ± 8.15771 (W 5.56064) | - | 🔵 faer-fork 4.84× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 63.0235 ± 0.639533 (W 0.311701) | 96.5359 ± 7.06792 (W 3.04972) | - | 🔵 faer-fork 1.53× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/1024x64/b1` | 2.03442 ± 0.211641 (W 0.00706529) | 8.66685 ± 1.95956 (W 1.66494) | - | 🔵 faer-fork 4.26× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/4096x256/b1` | 29.3672 ± 0.602979 (W 0.305481) | 187.079 ± 4.97895 (W 1.56267) | - | 🔵 faer-fork 6.37× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/1024x64/b1` | 3.82382 ± 0.0502238 (W 0.0626199) | 17.7407 ± 1.41325 (W 0.628405) | - | 🔵 faer-fork 4.64× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 3.83332 ± 0.302813 (W 0.00731117) | 10.3781 ± 0.913364 (W 0.554646) | - | 🔵 faer-fork 2.71× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 67.9089 ± 0.148894 (W 0.58979) | 117.397 ± 2.30573 (W 35.7031) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/4096x256/b1 [api-inclusive]` | 70.1819 ± 0.602712 (W 0.873754) | 118.162 ± 0.88439 (W 11.5935) | - | 🔵 faer-fork 1.68× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/1024x64/b1` | 2.66835 ± 0.015466 (W 0.0149581) | 14.1544 ± 0.433235 (W 0.566137) | - | 🔵 faer-fork 5.30× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 2.62913 ± 0.0898835 (W 0.00874048) | 6.28614 ± 1.11654 (W 0.509661) | - | 🔵 faer-fork 2.39× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 55.5313 ± 0.528681 (W 0.960591) | 123.823 ± 2.41995 (W 2.74055) | - | 🔵 faer-fork 2.23× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/4096x256/b1 [api-inclusive]` | 55.8377 ± 4.18136 (W 1.17855) | 123.247 ± 1.21669 (W 5.47208) | - | 🔵 faer-fork 2.21× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-tall, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/1024x64/b1` | 1.57848 ± 0.0237936 (W 0.00731995) | 2.60537 ± 0.00607616 (W 0.00319572) | - | 🔵 faer-fork 1.65× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/1024x64/b1 [api-inclusive]` | 1.85046 ± 0.0165287 (W 0.0119629) | 2.57367 ± 0.0152051 (W 0.00551086) | - | 🔵 faer-fork 1.39× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/4096x256/b1` | 36.9248 ± 4.25262 (W 4.35092) | 42.5174 ± 1.69258 (W 4.03885) | - | 🔵 faer-fork 1.15× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/4096x256/b1 [api-inclusive]` | 42.5789 ± 0.213564 (W 1.35263) | 47.5672 ± 2.45079 (W 4.29495) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [block(basis=64,target=64)]` | 0.722194 ± 0.00824024 (W 0.00704765) | 1.24799 ± 0.0638413 (W 0.0530691) | - | 🔵 faer-fork 1.73× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/1024x64/b1 [sequence(basis=64,target=64)]` | 0.521564 ± 0.120061 (W 0.00871577) | 1.41877 ± 0.0633289 (W 0.0975815) | - | 🔵 faer-fork 2.72× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [block(basis=256,target=256)]` | 12.0987 ± 0.310895 (W 0.0864429) | 8.73464 ± 0.044423 (W 0.347779) | - | 🔴 faer-fork 1.39× slower than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/4096x256/b1 [sequence(basis=256,target=256)]` | 12.0174 ± 0.184136 (W 0.077532) | 8.64008 ± 0.0553037 (W 0.385885) | - | 🔴 faer-fork 1.39× slower than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/1024x64/b1` | 0.702163 ± 0.0068395 (W 0.00488081) | 1.5623 ± 0.24997 (W 0.0458811) | 1.29698 ± 0.00170051 (W 0.00528063) | 🔵 faer-fork 2.22× faster than `faer-upstream` | 🔵 faer-fork 1.85× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/1024x64/b1 [api-inclusive]` | 0.931874 ± 0.014297 (W 0.00388297) | 1.12611 ± 0.0322408 (W 0.0104605) | - | 🔵 faer-fork 1.21× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/4096x256/b1` | 9.90168 ± 4.85075 (W 0.0361978) | 13.5154 ± 0.119339 (W 0.0566887) | 62.5918 ± 9.58649 (W 0.0631486) | · | 🔵 faer-fork 6.32× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/4096x256/b1 [api-inclusive]` | 15.225 ± 0.0218383 (W 0.111491) | 19.002 ± 0.0880771 (W 0.0611016) | - | 🔵 faer-fork 1.25× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/1024x64/b1` | 2.08732 ± 0.0447309 (W 0.0136364) | 11.6937 ± 0.948284 (W 0.755253) | 2.19383 ± 0.226707 (W 0.0219139) | 🔵 faer-fork 5.60× faster than `faer-upstream` | · | `!` between-start range over 5% |
| `qr/1024x64/b1 [api-inclusive]` | 3.35608 ± 0.230094 (W 0.0103436) | 8.64282 ± 1.89613 (W 0.679657) | - | 🔵 faer-fork 2.58× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/4096x256/b1` | 33.4235 ± 0.91695 (W 0.241656) | 63.9088 ± 0.345656 (W 1.32235) | 25.7107 ± 0.0875371 (W 0.341279) | 🔵 faer-fork 1.91× faster than `faer-upstream` | 🔴 faer-fork 1.30× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/4096x256/b1 [api-inclusive]` | 54.4054 ± 0.339112 (W 0.223358) | 77.4885 ± 7.64023 (W 3.95597) | - | 🔵 faer-fork 1.42× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/1024x64/b1` | 1.92121 ± 0.0604225 (W 0.00941308) | 8.70468 ± 1.35214 (W 1.40391) | 1.33743 ± 0.162295 (W 0.0374013) | 🔵 faer-fork 4.53× faster than `faer-upstream` | 🔴 faer-fork 1.44× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/4096x256/b1` | 28.7871 ± 1.5727 (W 0.289276) | 69.1226 ± 2.08639 (W 3.64388) | 15.2736 ± 0.972788 (W 0.715396) | 🔵 faer-fork 2.40× faster than `faer-upstream` | 🔴 faer-fork 1.88× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/1024x64/b1` | 3.84355 ± 0.0197509 (W 0.00856571) | 18.9793 ± 5.53334 (W 0.766446) | 6.69552 ± 0.460477 (W 0.182891) | 🔵 faer-fork 4.94× faster than `faer-upstream` | 🔵 faer-fork 1.74× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/1024x64/b1 [api-inclusive]` | 4.03347 ± 0.159514 (W 0.0744013) | 8.00469 ± 2.07832 (W 0.619288) | - | 🔵 faer-fork 1.98× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/4096x256/b1` | 63.6093 ± 3.28005 (W 0.928631) | 106.697 ± 0.638163 (W 6.41972) | 91.119 ± 4.32493 (W 4.21641) | 🔵 faer-fork 1.68× faster than `faer-upstream` | 🔵 faer-fork 1.43× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/4096x256/b1 [api-inclusive]` | 59.0445 ± 0.209359 (W 0.329549) | 109.677 ± 9.13262 (W 8.53952) | - | 🔵 faer-fork 1.86× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/1024x64/b1` | 2.66031 ± 0.10553 (W 0.00668712) | 14.4211 ± 0.682753 (W 0.756197) | 3.22204 ± 0.0833488 (W 0.0491376) | 🔵 faer-fork 5.42× faster than `faer-upstream` | 🔵 faer-fork 1.21× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/1024x64/b1 [api-inclusive]` | 2.72204 ± 0.180974 (W 0.00487088) | 11.8915 ± 4.21405 (W 0.875477) | - | 🔵 faer-fork 4.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/4096x256/b1` | 47.8477 ± 0.36292 (W 1.14044) | 110.919 ± 3.30836 (W 5.06948) | 51.3791 ± 2.51157 (W 3.36978) | 🔵 faer-fork 2.32× faster than `faer-upstream` | 🔵 faer-fork 1.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/4096x256/b1 [api-inclusive]` | 47.6986 ± 0.462435 (W 1.1026) | 112.692 ± 0.795918 (W 4.97934) | - | 🔵 faer-fork 2.36× faster than `faer-upstream` | - | `*` one row has no measurement here |

Not applicable to this population's shapes and reported as skipped: `cholesky/1024x64`, `cholesky/4096x256`, `eigh/1024x64`, `eigh/4096x256`, `full_piv_lu/1024x64`, `full_piv_lu/4096x256`, `householder_apply/1024x64`, `householder_apply/4096x256`, `lu/1024x64`, `lu/4096x256`, `qr/1024x64`, `qr/4096x256`, `qr_factor/1024x64`, `qr_factor/4096x256`, `solve/1024x64`, `solve/4096x256`, `svd_thin/1024x64`, `svd_thin/4096x256`, `svd_values/1024x64`, `svd_values/4096x256`, `triangular_solve/1024x64`, `triangular_solve/4096x256`, `upgrade_factor/1024x64`, `upgrade_factor/4096x256`.

## linalg-wide, f64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 15.2805 ± 0.184007 (W 0.1358) | 30.7767 ± 0.708171 (W 1.11406) | - | 🔵 faer-fork 2.01× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 35.2469 ± 0.960311 (W 0.151723) | 43.6282 ± 0.173887 (W 2.57797) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 0.989087 ± 0.0663781 (W 0.00605253) | 1.22743 ± 0.00134969 (W 0.00262209) | - | 🔵 faer-fork 1.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.79114 ± 0.0889502 (W 0.0252973) | 2.07164 ± 0.0403317 (W 0.00728215) | - | 🔵 faer-fork 1.16× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1` | 2.40751 ± 0.177642 (W 0.0347863) | 14.6929 ± 0.292085 (W 0.14336) | - | 🔵 faer-fork 6.10× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 12.4178 ± 0.192991 (W 0.136952) | 31.3803 ± 8.14794 (W 0.2443) | - | 🔵 faer-fork 2.53× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.171698 ± 0.00343187 (W 0.00419308) | 0.862141 ± 3.72362 (W 0.024907) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.360827 ± 0.00395286 (W 0.00382362) | 0.963975 ± 0.430031 (W 0.0412918) | - | 🔵 faer-fork 2.67× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1` | 10.5804 ± 0.261529 (W 0.0390874) | 27.6583 ± 1.06161 (W 0.478748) | - | 🔵 faer-fork 2.61× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 10.4515 ± 1.01884 (W 0.29283) | 35.1869 ± 4.2514 (W 0.49113) | - | 🔵 faer-fork 3.37× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 1.05184 ± 0.0126961 (W 0.0106011) | 2.86915 ± 0.108032 (W 0.0588504) | - | 🔵 faer-fork 2.73× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.521545 ± 0.0054493 (W 0.00465995) | 2.60024 ± 0.261983 (W 0.208232) | - | 🔵 faer-fork 4.99× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/256x4096/b1` | 9.89048 ± 0.0577086 (W 0.0449569) | 24.6324 ± 1.12444 (W 1.00647) | - | 🔵 faer-fork 2.49× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/64x1024/b1` | 1.00825 ± 0.00288625 (W 0.00727427) | 2.02335 ± 0.312698 (W 0.140394) | - | 🔵 faer-fork 2.01× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1` | 32.8771 ± 0.145801 (W 0.324985) | 149.031 ± 3.60212 (W 1.72552) | - | 🔵 faer-fork 4.53× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/256x4096/b1 [api-inclusive]` | 34.5915 ± 0.0249071 (W 0.34007) | 152.082 ± 6.12595 (W 5.5936) | - | 🔵 faer-fork 4.40× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 2.31516 ± 0.0745526 (W 0.00635722) | 12.1311 ± 0.450767 (W 0.299009) | - | 🔵 faer-fork 5.24× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.42557 ± 0.223221 (W 0.0483323) | 12.077 ± 2.82299 (W 0.418335) | - | 🔵 faer-fork 4.98× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1` | 29.1327 ± 0.0988459 (W 0.646976) | 111.28 ± 1.35138 (W 3.21254) | - | 🔵 faer-fork 3.82× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/256x4096/b1 [api-inclusive]` | 26.6165 ± 0.783717 (W 0.187598) | 107.032 ± 2.54118 (W 5.43586) | - | 🔵 faer-fork 4.02× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.59297 ± 0.0781544 (W 0.00367506) | 9.22882 ± 0.430944 (W 0.341967) | - | 🔵 faer-fork 5.79× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.73139 ± 0.264889 (W 0.00860683) | 5.6816 ± 0.565368 (W 0.334001) | - | 🔵 faer-fork 3.28× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-wide, f64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 27.7945 ± 0.094514 (W 0.263098) | 31.7742 ± 0.368676 (W 0.541688) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 29.724 ± 0.102125 (W 0.321897) | 32.6128 ± 0.279497 (W 1.78616) | - | 🔵 faer-fork 1.10× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 1.50847 ± 0.0400619 (W 0.0114633) | 1.67266 ± 0.0269191 (W 0.00512189) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 1.5757 ± 0.0335544 (W 0.0107026) | 1.60428 ± 0.0102087 (W 0.0072067) | - | · | - | `*` one row has no measurement here |
| `lu/256x4096/b1` | 2.27635 ± 0.118879 (W 0.0375504) | 4.98642 ± 0.156281 (W 0.221615) | 2.92048 ± 0.196796 (W 0.228309) | 🔵 faer-fork 2.19× faster than `faer-upstream` | 🔵 faer-fork 1.28× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 4.43644 ± 0.036768 (W 0.0382793) | 7.37679 ± 0.23184 (W 0.203254) | - | 🔵 faer-fork 1.66× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.153457 ± 0.035441 (W 0.00248814) | 0.42596 ± 0.023101 (W 0.0371701) | 0.324345 ± 0.00579276 (W 0.0272221) | 🔵 faer-fork 2.78× faster than `faer-upstream` | 🔵 faer-fork 2.11× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.214571 ± 0.0219904 (W 0.00187999) | 0.580177 ± 0.159814 (W 0.04388) | - | 🔵 faer-fork 2.70× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1` | 2.14192 ± 0.0935645 (W 0.0438141) | 23.4014 ± 0.453695 (W 0.544105) | 2.3764 ± 0.0649393 (W 0.104713) | 🔵 faer-fork 10.93× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 4.10044 ± 0.0341623 (W 0.0325445) | 23.6439 ± 0.53489 (W 0.401801) | - | 🔵 faer-fork 5.77× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.236052 ± 0.00468701 (W 0.00217142) | 2.05481 ± 0.151172 (W 0.142199) | 0.565887 ± 0.04981 (W 0.0266295) | 🔵 faer-fork 8.70× faster than `faer-upstream` | 🔵 faer-fork 2.40× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.366577 ± 0.00914858 (W 0.00746866) | 2.79699 ± 0.138052 (W 0.154984) | - | 🔵 faer-fork 7.63× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/256x4096/b1` | 1.91489 ± 0.00818535 (W 0.0140996) | 20.4301 ± 2.88425 (W 1.23612) | 2.24476 ± 0.0612322 (W 0.0586077) | 🔵 faer-fork 10.67× faster than `faer-upstream` | 🔵 faer-fork 1.17× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/64x1024/b1` | 0.192649 ± 0.00559418 (W 0.00261262) | 1.99462 ± 0.452463 (W 0.0831488) | 0.288743 ± 0.00439035 (W 0.00491705) | 🔵 faer-fork 10.35× faster than `faer-upstream` | 🔵 faer-fork 1.50× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/256x4096/b1` | 35.8109 ± 0.800037 (W 0.870361) | 148.958 ± 3.06932 (W 4.40888) | 126.464 ± 0.758331 (W 0.5861) | 🔵 faer-fork 4.16× faster than `faer-upstream` | 🔵 faer-fork 3.53× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 36.7424 ± 0.431676 (W 0.854665) | 144.721 ± 0.995195 (W 2.9439) | - | 🔵 faer-fork 3.94× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 2.35209 ± 0.1755 (W 0.00687354) | 11.6681 ± 0.263662 (W 0.215994) | 6.39634 ± 0.272704 (W 0.047345) | 🔵 faer-fork 4.96× faster than `faer-upstream` | 🔵 faer-fork 2.72× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 2.49825 ± 0.267289 (W 0.00590169) | 11.1033 ± 3.20011 (W 1.04557) | - | 🔵 faer-fork 4.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1` | 28.7043 ± 0.796292 (W 1.001) | 109.226 ± 1.49866 (W 2.05781) | 105.885 ± 0.752055 (W 1.86436) | 🔵 faer-fork 3.81× faster than `faer-upstream` | 🔵 faer-fork 3.69× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 27.8519 ± 1.61642 (W 0.977055) | 110.06 ± 1.69842 (W 2.83717) | - | 🔵 faer-fork 3.95× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1` | 1.54947 ± 0.0222769 (W 0.00511863) | 9.3102 ± 0.234414 (W 0.340856) | 4.15013 ± 0.0437287 (W 0.0114864) | 🔵 faer-fork 6.01× faster than `faer-upstream` | 🔵 faer-fork 2.68× faster than `lapack-mkl` |  |
| `svd_values/64x1024/b1 [api-inclusive]` | 1.66338 ± 0.183437 (W 0.00690562) | 8.45201 ± 1.5121 (W 0.295225) | - | 🔵 faer-fork 5.08× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-wide, c64, c order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 37.3265 ± 0.243361 (W 1.3735) | 44.618 ± 2.9031 (W 5.01785) | - | 🔵 faer-fork 1.20× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 89.855 ± 0.59872 (W 0.598047) | 99.6496 ± 4.40423 (W 0.337168) | - | 🔵 faer-fork 1.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/64x1024/b1` | 1.52289 ± 0.0143877 (W 0.00701054) | 2.54654 ± 0.0123977 (W 0.00543983) | - | 🔵 faer-fork 1.67× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 2.45451 ± 0.00519469 (W 0.00806226) | 3.54317 ± 0.120433 (W 0.0106781) | - | 🔵 faer-fork 1.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1` | 3.39816 ± 0.0986425 (W 0.0391071) | 13.1974 ± 0.188936 (W 0.153915) | - | 🔵 faer-fork 3.88× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 14.7706 ± 0.120981 (W 0.117297) | 16.8738 ± 0.548135 (W 0.231599) | - | 🔵 faer-fork 1.14× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1` | 0.307285 ± 0.00691833 (W 0.00485126) | 0.955515 ± 0.0270136 (W 0.0530427) | - | 🔵 faer-fork 3.11× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.62497 ± 0.0123128 (W 0.0038786) | 0.84073 ± 0.213709 (W 0.0168876) | - | 🔵 faer-fork 1.35× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1` | 7.77012 ± 0.501539 (W 0.0257853) | 21.3633 ± 0.934417 (W 0.350842) | - | 🔵 faer-fork 2.75× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 13.0063 ± 0.353251 (W 0.212635) | 29.2609 ± 29.8512 (W 1.01543) | - | · | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1` | 0.85317 ± 0.00558257 (W 0.00634847) | 3.39507 ± 0.110058 (W 0.346456) | - | 🔵 faer-fork 3.98× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.822049 ± 0.0111068 (W 0.00524634) | 2.9954 ± 3.09172 (W 0.173754) | - | 🔵 faer-fork 3.64× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/256x4096/b1` | 6.89149 ± 0.046729 (W 0.0088011) | 19.3212 ± 0.131428 (W 0.325398) | - | 🔵 faer-fork 2.80× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr_factor/64x1024/b1` | 0.801638 ± 0.0048355 (W 0.00462735) | 2.25334 ± 0.377281 (W 0.182137) | - | 🔵 faer-fork 2.81× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1` | 59.4189 ± 0.533805 (W 0.633037) | 110.736 ± 3.88583 (W 2.81079) | - | 🔵 faer-fork 1.86× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/256x4096/b1 [api-inclusive]` | 60.6601 ± 0.325505 (W 0.510476) | 111.391 ± 0.492797 (W 9.31916) | - | 🔵 faer-fork 1.84× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_thin/64x1024/b1` | 3.86207 ± 0.103749 (W 0.013575) | 18.9104 ± 0.750826 (W 1.52797) | - | 🔵 faer-fork 4.90× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 3.8274 ± 0.30256 (W 0.0846513) | 10.9245 ± 2.22407 (W 0.530415) | - | 🔵 faer-fork 2.85× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1` | 45.9613 ± 1.90553 (W 1.54983) | 112.232 ± 3.54238 (W 2.0755) | - | 🔵 faer-fork 2.44× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1 [api-inclusive]` | 45.9308 ± 0.395917 (W 1.20049) | 113.94 ± 2.17074 (W 3.11737) | - | 🔵 faer-fork 2.48× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.63604 ± 0.0900172 (W 0.00788134) | 13.3878 ± 0.488916 (W 0.814734) | - | 🔵 faer-fork 5.08× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 2.59896 ± 0.167238 (W 0.0054762) | 11.6938 ± 1.18196 (W 1.70185) | - | 🔵 faer-fork 4.50× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-wide, c64, f order, 64T (CPU 0-63)

| case | faer-fork (ms) | faer-upstream (ms) | lapack-mkl (ms) | vs `faer-upstream` | vs `lapack-mkl` | notes |
|---|---|---|---|---|---|---|
| `full_piv_lu/256x4096/b1` | 80.8981 ± 0.0909782 (W 0.26804) | 90.618 ± 0.332381 (W 0.638687) | - | 🔵 faer-fork 1.12× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/256x4096/b1 [api-inclusive]` | 85.6085 ± 0.579783 (W 2.05806) | 93.3531 ± 0.509369 (W 0.447831) | - | 🔵 faer-fork 1.09× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1` | 2.10648 ± 0.0126857 (W 0.0105982) | 3.15822 ± 0.0104817 (W 0.00378213) | - | 🔵 faer-fork 1.50× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `full_piv_lu/64x1024/b1 [api-inclusive]` | 2.32387 ± 0.0135404 (W 0.00446755) | 3.10581 ± 0.0889429 (W 0.00718597) | - | 🔵 faer-fork 1.34× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/256x4096/b1` | 3.25901 ± 0.0218148 (W 0.0326396) | 5.78119 ± 0.183815 (W 0.339521) | 3.6236 ± 0.0562729 (W 0.0126451) | 🔵 faer-fork 1.77× faster than `faer-upstream` | 🔵 faer-fork 1.11× faster than `lapack-mkl` | `!` between-start range over 5% |
| `lu/256x4096/b1 [api-inclusive]` | 7.67521 ± 0.0379395 (W 0.147663) | 11.2993 ± 0.238182 (W 0.155068) | - | 🔵 faer-fork 1.47× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `lu/64x1024/b1` | 0.281683 ± 0.0399707 (W 0.00368667) | 0.465222 ± 0.0142535 (W 0.0204206) | 0.376448 ± 0.0260472 (W 0.0180221) | 🔵 faer-fork 1.65× faster than `faer-upstream` | 🔵 faer-fork 1.34× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/64x1024/b1 [api-inclusive]` | 0.515504 ± 0.0263892 (W 0.00243502) | 0.666912 ± 0.0748549 (W 0.0284485) | - | 🔵 faer-fork 1.29× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/256x4096/b1` | 3.21954 ± 0.0199862 (W 0.0186223) | 17.7673 ± 80.7415 (W 0.273776) | 5.77832 ± 0.0227719 (W 0.117256) | · | 🔵 faer-fork 1.79× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/256x4096/b1 [api-inclusive]` | 7.96071 ± 0.193774 (W 0.174867) | 22.6933 ± 0.535352 (W 2.13086) | - | 🔵 faer-fork 2.85× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `qr/64x1024/b1` | 0.40468 ± 0.000798628 (W 0.00564152) | 2.94162 ± 0.214552 (W 0.293311) | 0.83814 ± 0.00434342 (W 0.0121377) | 🔵 faer-fork 7.27× faster than `faer-upstream` | 🔵 faer-fork 2.07× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/64x1024/b1 [api-inclusive]` | 0.64088 ± 0.010907 (W 0.00618728) | 2.08656 ± 0.100628 (W 0.174125) | - | 🔵 faer-fork 3.26× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/256x4096/b1` | 2.83642 ± 0.125424 (W 0.0115069) | 16.466 ± 7.06083 (W 20.7907) | 5.11392 ± 0.0584989 (W 0.0960733) | 🔵 faer-fork 5.81× faster than `faer-upstream` | 🔵 faer-fork 1.80× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/64x1024/b1` | 0.361467 ± 0.00602141 (W 0.00231496) | 2.20727 ± 0.460054 (W 0.104919) | 0.614609 ± 0.0119513 (W 0.0103702) | 🔵 faer-fork 6.11× faster than `faer-upstream` | 🔵 faer-fork 1.70× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/256x4096/b1` | 69.5652 ± 0.0296662 (W 0.735015) | 119.085 ± 1.12495 (W 1.09902) | 135.601 ± 2.32488 (W 0.370753) | 🔵 faer-fork 1.71× faster than `faer-upstream` | 🔵 faer-fork 1.95× faster than `lapack-mkl` |  |
| `svd_thin/256x4096/b1 [api-inclusive]` | 71.2734 ± 4.25713 (W 0.457714) | 120.462 ± 0.795134 (W 9.77182) | - | 🔵 faer-fork 1.69× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/64x1024/b1` | 3.82381 ± 0.12414 (W 0.0758228) | 19.8781 ± 0.810735 (W 0.73684) | 9.00016 ± 1.31962 (W 0.0610955) | 🔵 faer-fork 5.20× faster than `faer-upstream` | 🔵 faer-fork 2.35× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/64x1024/b1 [api-inclusive]` | 3.81106 ± 0.310349 (W 0.00954254) | 10.4804 ± 0.222972 (W 0.528399) | - | 🔵 faer-fork 2.75× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/256x4096/b1` | 54.4359 ± 0.354749 (W 1.86884) | 121.059 ± 1.54924 (W 16.8195) | 74.633 ± 0.31467 (W 0.690454) | 🔵 faer-fork 2.22× faster than `faer-upstream` | 🔵 faer-fork 1.37× faster than `lapack-mkl` |  |
| `svd_values/256x4096/b1 [api-inclusive]` | 54.458 ± 0.706328 (W 0.741344) | 120.549 ± 2.71916 (W 4.60901) | - | 🔵 faer-fork 2.21× faster than `faer-upstream` | - | `*` one row has no measurement here |
| `svd_values/64x1024/b1` | 2.72284 ± 0.0378836 (W 0.0296649) | 14.3056 ± 0.761037 (W 0.264808) | 4.78852 ± 0.034745 (W 0.0180461) | 🔵 faer-fork 5.25× faster than `faer-upstream` | 🔵 faer-fork 1.76× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/64x1024/b1 [api-inclusive]` | 2.86367 ± 0.213721 (W 0.0092653) | 7.49179 ± 2.51161 (W 0.621363) | - | 🔵 faer-fork 2.62× faster than `faer-upstream` | - | `*` one row has no measurement here; `!` between-start range over 5% |

Not applicable to this population's shapes and reported as skipped: `cholesky/256x4096`, `cholesky/64x1024`, `eigh/256x4096`, `eigh/64x1024`, `full_piv_lu/256x4096`, `full_piv_lu/64x1024`, `lu/256x4096`, `lu/64x1024`, `qr/256x4096`, `qr/64x1024`, `qr_factor/256x4096`, `qr_factor/64x1024`, `solve/256x4096`, `solve/64x1024`, `svd_thin/256x4096`, `svd_thin/64x1024`, `svd_values/256x4096`, `svd_values/64x1024`, `triangular_solve/256x4096`, `triangular_solve/64x1024`.

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

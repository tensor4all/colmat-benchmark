<!-- generated from data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261202T210335Z-f79457c5-alloc-plumb/report.md by scripts/publish_report.py; the report below is the source of truth -->

# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

- colmat (fork, measured) commit: `f79457c53fe1e8f4aca41a79757981c68b8035b1`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `96cf6cc1b55a6ee2cae3d3d55484a97002955d9f`
- toolkit commit: `4a0c251c8f714bb3bfebd77c887811c38d5181f4`
- measured binary SHA-256: `f8f9962ae4c08cedd5309da60a6bdc029f557f43cd885e64dc9e038e44eda940`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-02T22:59:27.048687Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label f79457c5-alloc-plumb --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261202T210335Z-f79457c5-alloc-plumb/`

## What was measured

- **Workload** — Direct calls into one faer revision: square and rectangular dense matrices, C (row-major) and F (column-major) order, `f64` and `c64`. A shape is `N` for square, `MxN` for rectangular, or `MxKxN` for `gemm`, which is a three-index operation and cannot be written as two. Sizes are the matrix dimensions, not a memory budget, so a case name says exactly what was factored. `gemm` measures `linalg::matmul::matmul` into a caller-prepared destination with `Accum::Replace`; there is no operator path, so one shape is one work.
  Source: The fork's own public API (`faer/src/linalg`): `matmul`, the QR factor and composite, `upgrade_householder_factor`, the block/sequence Householder apply, LU and full-pivot LU, Cholesky, triangular solve, solve, thin SVD, singular values and the symmetric/nonsymmetric eigensolvers. Inputs are seeded from the case, so `verify` and `run` measure the same matrices and a rerun is reproducible.
  Known blind spot: ohtaka-cpu only. NOT L3-LOCAL: on the ohtaka-cpu profile the L3 domains are 4 CPUs each (32 of them), so no thread row above 1T sits in one L3 domain, unlike the evo2 profile's one-domain cells. 16T spans 4 L3 domains (the fewest that give 16 CPUs; NUMA node 0), 32T 8, 64T 16 and 128T 32, each whole, with the recorder pinned outside them for the rows below 128T. Read these cells as N threads over N/4 private 16 MiB caches, not as a shared-L3 measurement; the sets can be checked against the node's cache topology with `python3 scripts/cpu_sets.py check ohtaka-cpu` on a compute node (#143; it was run there and agreed with these sets; CI runs it only against a synthetic 32x4 topology, so on a real node it is run by hand).
  Known blind spot: ohtaka-fat L3 layout (colmat-benchmark#101, #156): 4 sockets of 28 cores, one 39424 KiB L3 per socket (4 domains of 28 CPUs, one per NUMA node; node k = CPUs that are k mod 4). Rows below 112T are NUMA-symmetric over nodes 0-2 (colmat-benchmark#170): 16T is 6/5/5 cores of nodes 0/1/2, 32T 11/11/10, 64T 22/21/21, 112T every core (28 per node), so every row below 112T spans three L3 domains and none is L3-local. Pages recorded before #170 used a different definition (16T 16/0/0/0, 32T 28/4/0/0, 64T 28/28/8/0) and are not comparable at 32T and 64T. The CPUs are named one by one in the profile's thread_rows because the numbering interleaves the sockets. The observing side runs in NUMA node 3, which no row below 112T measures.
  Known blind spot: ohtaka-fat machine state and arm: the node exposes cpufreq, so turbo and governor are recorded by the run instead of declared. BOOST IS ON for ohtaka-fat runs and they are not comparable with a boost-off run: the node exposes `intel_pstate/no_turbo` = 0, an unprivileged job cannot switch it off, and the recorder is started with `FBENCH_ALLOW_BOOST=1`, which prints the warning, keeps the raw switch in `host.power` and records the deviation instead of refusing (the same condition the 2026-11-22 ohtaka-fat pages were recorded under; docs/benchmark-set.md requires no power state). A boost-off comparison needs the operator to turn the switch off and another run. MKL is the only arm on this profile (an Intel host is compared with the library an Intel user links; #156), so a run on it measures the colmat fork and MKL only, again without the upstream faer row. The 112T row measures every core and has no observer CPU; it is declared per row (observer empty) and the run records observer unavailable for the whole invocation, which says nothing about the rows below 112T that did have one.
  Known blind spot: Only the faer entry points are measured. tlinalg's packing, batch loop and lane policy, tenferro's tensor construction and dtype dispatch, and the small-`m` decode-projection shapes are other repositories' rows (tlinalg-benchmark, tenferro-benchmark).
  Known blind spot: Vendor C-order cells use CBLAS/LAPACKE row-major entry points. Workspace allocation or layout conversion internal to those APIs remains timed; these are not prepared-column-major or transpose measurements.
  Known blind spot: `gemm` covers the tall class's two Householder legs (a 16-wide basis and a 240-column target over 4096 rows: the reduction and the write-back) beside a vendor `?gemm` on the same leg. A single leg beside a vendor gemm is a diagnostic reference, not the equivalent implementation of the whole update, and the row is labelled accordingly.
  Known blind spot: `householder_apply` measures block apply and the one-block sequence form as two distinct rows, labelled with basis width min(m,n) and target width n. QR fixture preparation is outside timing. Independently varied basis/target widths and multi-panel sequences are not covered.
  Known blind spot: Allocation performed inside the measured call stays inside the clock. The fork's two row splits allocate their partial buffers inside the public call, and the public scratch function does not expose them; the campaign reports that as it is instead of changing faer's API to make the boundary look cleaner.
  Known blind spot: `cholesky`, `eigh`, `solve` and `triangular_solve` are measured on square shapes only: the matrix they factor or solve with is square by definition (self-adjoint for the first two, a triangular factor for the last). `lu` and `full_piv_lu` are not gated that way -- they take the declared rectangular shapes too, with `min(m, n)` pivots and a trapezoidal `L` or `U`, which is what `dgetrf` does as well -- so a rectangular LU cell is measured in both orders beside its square one.
  Known blind spot: BLIS, sparse, iterative and GPU arms are later declarations, not machinery built now.
  Known blind spot: A vendor arm records the library it linked. Only OpenBLAS reports the kernel its runtime dispatched to; MKL names no kernel and no processor count, so its manifest leaves both empty rather than inferring them.
  Known blind spot: The upstream faer row is not measured on this profile: the 2-process-set budget (`--aa 2`) needs a 2-row arm, so only the colmat fork and the host's one vendor arm (OpenBLAS on ohtaka-cpu, MKL on ohtaka-fat) are measured. The upstream faer revision printed in the page header is the pinned baseline of the campaign, not a measured column.
  Known blind spot: Machine state on ohtaka-cpu (ohtaka-fat is in its own note): the ISSP ohtaka F1cpu compute node exposes no cpufreq interface, so boost and governor are unrecorded; the layout is 2 sockets, 8 NUMA nodes of 16 cores (node k = CPUs 16k..16k+15), SMT off, 16 MiB L3 per 4-core CCX.
  Known blind spot: ohtaka-cpu has no MKL arm (OpenBLAS only, a node-time budget decision, #156) and no SMT: this suite is measured there on one ISSP ohtaka F1cpu node with SMT off; at 128T every CPU is measured and no observer CPU exists (the run is recorded with an observer-unavailable caveat that covers the whole run, although the recorder was pinned to CPUs 64-127 for the rows up to 64T).
  Known blind spot: Coverage is the declared grid only (see `runs`): the twelve families the landing page compares (gemm, lu, cholesky, solve, qr_factor, qr, eigh, svd_thin, svd_values, full_piv_lu, triangular_solve, householder_apply) at the sizes and thread budgets of the ohtaka-cpu profile, f64 and F order only. `eig` (the non-symmetric eigensolver) and `upgrade_factor` are not declared: the harness implements neither for any row. Runs recorded before this declaration widened (colmat-benchmark#129) measured gemm, lu, cholesky and qr_factor only; their pages stay what they measured and are not a coverage claim for the other families.
  Known blind spot: `full_piv_lu` is declared on square shapes only, because its vendor route is LAPACK `?getc2`, which is square only (#133); the faer rows would take a rectangular shape, but a rectangular cell would have no vendor opponent. `?getc2` is also the unblocked, level-2 routine against colmat's blocked `full_piv_lu`, with no vendor-blocked alternative, so the vendor row does not scale with the thread budget the way the faer row does: that row measures the route, not a like-for-like algorithm (`fbench info` prints it as `route_difference.full_piv_lu`).
  Known blind spot: Rectangular shapes (the tall and wide populations) carry only the families defined on them: `lu`, `qr_factor`, `qr`, `svd_values`, `svd_thin`, and `householder_apply` on the tall shape. `cholesky`, `solve`, `triangular_solve`, `eigh` and `full_piv_lu` are square-only here and appear in the square populations alone; `householder_apply` is not declared on the wide shape, as in the zen5 suites. The `cholesky`/`eigh`/`solve`/`triangular_solve` sentence above describes the harness's gate; on this profile the declaration never reaches it.
  Known blind spot: `householder_apply`, `triangular_solve` and `full_piv_lu` vendor routes (`?larfb`/`?ormqr`, `?trsm`, `?getc2`) take the operands the faer rows built: reflectors, `T` (`?larft`) and the triangular factor are prepared outside timing, so the vendor row times the apply or solve alone, as the faer rows do (`docs/reliable-measurement.md`).
  Known blind spot: The boundary population is 1023 and 1025, the zen5 suites' 255/257 and 511/513 block-boundary diagnostic moved up to this suite's tier; it stays at or below 2048, which is this suite's ceiling. The 2047/2049 pair is not declared: 2049 would cross into the large suite's tier.
- **Rows** — one row per engine in every table below:
  - `colmat` — (undocumented in the suite declaration)
  - `lapack-openblas` — CBLAS `?gemm` plus LAPACK drivers linked against OpenBLAS: vendor calls and their marshalling, vendor-owned threading. The vendor's own thread budget is set by the harness before the row and read back, and the vendor identity and the dispatched kernel are recorded in the manifest.
    Identity: the OpenBLAS build recorded in this run's manifest (`providers[openblas]`)
    Caveat: LAPACK and BLAS own their threading, so this row's thread budget is the vendor's, not the harness pool's. Where a family has no LAPACK route the row is absent and the CSV says the case was skipped for it. On ohtaka-cpu this is the distribution's OpenBLAS 0.3.15 (package openblas-threads-0.3.15-4.el8, DYNAMIC_ARCH, /usr/lib64/libopenblasp.so.0), not a from-source build: the compute nodes have no DNS, so the vendored OpenBLAS build cannot run there (#143). The other OpenBLAS arms of the campaign are 0.3.32, so these vendor ratios are against a 2021 library and are not comparable with them.
    As measured: linked shared; openblas 0.3.15; kernel dispatched to `Zen`; pthread threading; config `OpenBLAS 0.3.15 DYNAMIC_ARCH NO_AFFINITY Zen MAX_THREADS=128; mapped=/usr/lib64/libopenblasp-r0.3.15.so`

## Hardware

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u01n4`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`

Every timed cell matches a successful verification census, including operation variants.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 2.18%, worst 196.01% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 180 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 1.20%. A cell whose `±`, `!` or `p` is as large as the difference you are reading is not evidence of a regression.
The `vs colmat` column is the rotation-averaged ratio
exp(mean over starts of log(engine median / colmat median)),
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
two rows (combined between-start SD, floored at 5%), larger than the sum of the two rows' `±`
and larger than each row's `W`, always with the measured library as the subject:
`🔵 <row> X faster than <row>` / `🔴 <row> X slower than <row>` (the subject is the first column of the table, the compared row is named in
the cell, not only in the column header), `·` inside the band or within the rows' `±`, `?` a row's
`W` is as large as the difference (not evidence either way; rerun the cell), `(marginal: …)` a
verdict whose largest spread is at least 60% of its difference, `-` that row is not
measured in this arm. `notes` carries the cell warnings (`*` a declared row has no measurement,
`!` between-start range over 5%, `p` position effect over 5%, dispatch-dominated means the
row is under 20 us so 4T/8T pay thread-region start-up). Per-start ratios and every
chronological sample are in the run directory named at the top of this page (`run*.csv`).
These describe the recorded revisions; they are not a regression claim.

## gemm-ohtaka, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 514.122 ± 2.66534 (W 1.78579) | 417.346 ± 1.47132 (W 0.636398) | 🔴 colmat 1.23× slower than `lapack-openblas` |  |

## gemm-ohtaka, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 48.3111 ± 0.0947756 (W 0.295714) | 60.6886 ± 1.01498 (W 0.793794) | 🔵 colmat 1.26× faster than `lapack-openblas` |  |

## gemm-ohtaka, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 34.4813 ± 1.54181 (W 0.111645) | 68.3484 ± 11.2159 (W 1.22491) | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 36.997 ± 1.93302 (W 0.190527) | 74.4512 ± 11.6108 (W 9.15961) | 🔵 colmat 2.01× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 41.8587 ± 5.31438 (W 0.210142) | 131.41 ± 5.10471 (W 10.6566) | 🔵 colmat 3.14× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 166.76 ± 6.87294 (W 1.73071) | 81.3078 ± 1.49159 (W 1.15569) | 🔴 colmat 2.05× slower than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 143.053 ± 0.99441 (W 1.35735) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 2727.25 ± 15.8652 (W 16.7784) | 2896.99 ± 2.71037 (W 7.30488) | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 2737.72 ± 5.01419 (W 25.9587) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 3270.35 ± 11.8973 (W 20.3727) | 41268.4 ± 262.975 (W 28.3224) | 🔵 colmat 12.62× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3249.07 ± 0.327612 (W 10.7909) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 1009.05 ± 5.52164 (W 12.194) | 1074.86 ± 1.68973 (W 5.60329) | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 1004.03 ± 9.66131 (W 8.19419) | 1398.08 ± 6.26151 (W 6.5106) | 🔵 colmat 1.39× faster than `lapack-openblas` |  |
| `lu/n2048/b1` | 182.059 ± 1.99183 (W 1.23931) | 189.18 ± 0.482419 (W 1.98939) | · |  |
| `lu/n2048/b1 [api-inclusive]` | 207.804 ± 1.84131 (W 1.14418) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 1072.32 ± 4.68616 (W 1.60216) | 2219.88 ± 3.10676 (W 8.24749) | 🔵 colmat 2.07× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 1078.22 ± 1.55783 (W 18.094) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 406.33 ± 3.3292 (W 5.1785) | 828.493 ± 2.06662 (W 1.98704) | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 172.946 ± 3.37539 (W 0.951274) | 166.59 ± 0.325155 (W 0.433999) | · |  |
| `solve/n2048/b1 [api-inclusive]` | 195.385 ± 0.230786 (W 0.981751) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 7309.22 ± 13.3395 (W 17.4846) | 9274.22 ± 156.302 (W 11.7918) | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `svd_thin/n2048/b1 [api-inclusive]` | 7257.27 ± 65.694 (W 65.5971) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 5071.32 ± 81.8644 (W 6.13461) | 5848.55 ± 2.99854 (W 9.3474) | 🔵 colmat 1.15× faster than `lapack-openblas` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 5100.41 ± 15.4701 (W 4.5008) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 2.03515 ± 0.161644 (W 0.0801257) | 3.06539 ± 0.000340118 (W 0.024319) | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.854 ± 0.362111 (W 0.80825) | 18.8851 ± 0.698126 (W 0.345214) | 🔵 colmat 1.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 30.2959 ± 0.609557 (W 1.07742) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 270.397 ± 1.57299 (W 2.70856) | 1189.46 ± 1.97426 (W 3.84683) | 🔵 colmat 4.40× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 283.763 ± 0.301384 (W 2.87389) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 187.233 ± 2.73558 (W 24.7191) | 38783.6 ± 115.841 (W 37.8616) | 🔵 colmat 207.14× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 188.371 ± 38.585 (W 53.7292) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 116.415 ± 3.91274 (W 1.59503) | 550.513 ± 4.83883 (W 3.32732) | 🔵 colmat 4.73× faster than `lapack-openblas` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 115.789 ± 1.14677 (W 0.472247) | 738.685 ± 16.8001 (W 4.00177) | 🔵 colmat 6.38× faster than `lapack-openblas` |  |
| `lu/n2048/b1` | 41.8913 ± 0.0111603 (W 1.57073) | 56.4075 ± 0.924632 (W 0.612336) | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/n2048/b1 [api-inclusive]` | 69.9736 ± 0.0949206 (W 1.69314) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 83.7532 ± 0.154965 (W 1.0688) | 1180.34 ± 21.4291 (W 6.19716) | 🔵 colmat 14.09× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 114.321 ± 0.642332 (W 2.33729) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 44.3292 ± 0.542686 (W 0.911793) | 419.721 ± 1.7603 (W 1.45069) | 🔵 colmat 9.47× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 40.4866 ± 0.418949 (W 1.0652) | 56.9775 ± 0.905857 (W 0.980427) | 🔵 colmat 1.41× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 69.9218 ± 1.77759 (W 1.67409) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 745.267 ± 32.3817 (W 23.8626) | 4221.29 ± 332.161 (W 8.59336) | 🔵 colmat 5.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 786.53 ± 39.834 (W 39.8621) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 390.267 ± 3.3149 (W 16.5308) | 2543.54 ± 58.6823 (W 14.9381) | 🔵 colmat 6.52× faster than `lapack-openblas` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 432.313 ± 7.92323 (W 36.3017) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 0.346301 ± 0.0260986 (W 0.011545) | 3.03275 ± 0.0443985 (W 0.0187815) | 🔵 colmat 8.76× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 19.6293 ± 0.0629954 (W 1.57589) | 22.3698 ± 4.94131 (W 1.08468) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 32.2007 ± 0.784905 (W 1.44485) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 273.47 ± 0.0378415 (W 4.62368) | 1144.49 ± 62.4094 (W 2.5934) | 🔵 colmat 4.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 275.744 ± 2.24125 (W 5.07613) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 132.197 ± 24.9271 (W 22.8527) | 38993.1 ± 45.5141 (W 21.5735) | 🔵 colmat 294.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 168.313 ± 12.7439 (W 19.6544) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 82.9371 ± 4.32418 (W 0.870213) | 547.376 ± 3.66187 (W 10.13) | 🔵 colmat 6.60× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 79.557 ± 2.82512 (W 1.9001) | 636.11 ± 51.7165 (W 3.87709) | 🔵 colmat 8.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 46.9808 ± 1.72845 (W 0.833821) | 88.3588 ± 8.15066 (W 1.05961) | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 67.7816 ± 0.504141 (W 0.896059) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 78.1753 ± 1.06377 (W 2.97822) | 1117.34 ± 23.3492 (W 5.16067) | 🔵 colmat 14.29× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 110.292 ± 6.01352 (W 3.59508) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 46.1726 ± 0.61478 (W 0.994128) | 363.195 ± 0.330369 (W 31.7482) | 🔵 colmat 7.87× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 41.2801 ± 1.05379 (W 0.950991) | 94.4784 ± 2.20301 (W 1.88187) | 🔵 colmat 2.29× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 68.0302 ± 0.401376 (W 0.644447) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1075.85 ± 1.94953 (W 79.0732) | 3977.81 ± 93.2095 (W 148.835) | 🔵 colmat 3.70× faster than `lapack-openblas` |  |
| `svd_thin/n2048/b1 [api-inclusive]` | 1071.35 ± 1.25614 (W 110.964) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 629.028 ± 59.3945 (W 114.65) | 2143.59 ± 156.902 (W 116.725) | 🔵 colmat 3.41× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 693.204 ± 89.3134 (W 71.9192) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.413332 ± 0.0183699 (W 0.0256819) | 3.00803 ± 0.074027 (W 0.0274622) | 🔵 colmat 7.28× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 21.2412 ± 0.0450632 (W 0.572131) | 24.5655 ± 0.932863 (W 1.29779) | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 33.6699 ± 0.803286 (W 1.51158) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 415.61 ± 9.61524 (W 10.4357) | 1489.57 ± 60.674 (W 27.0925) | 🔵 colmat 3.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 558.784 ± 17.7355 (W 120.08) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 101.015 ± 2.47477 (W 3.96722) | 39613.7 ± 692.391 (W 585.705) | 🔵 colmat 392.16× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 124.847 ± 6.08482 (W 2.42257) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 70.3651 ± 12.0912 (W 1.03923) | 562.05 ± 11.7879 (W 14.7981) | 🔵 colmat 7.99× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 75.6386 ± 13.2412 (W 1.80482) | 803.631 ± 30.8689 (W 26.9928) | 🔵 colmat 10.62× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 55.1592 ± 6.21605 (W 2.30442) | 141.941 ± 61.811 (W 5.74337) | 🔵 colmat 2.57× faster than `lapack-openblas` (marginal: spread 0.78 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 71.7625 ± 1.79775 (W 0.887047) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 91.0635 ± 0.93011 (W 3.93768) | 1274.4 ± 57.2754 (W 10.1027) | 🔵 colmat 13.99× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n2048/b1 [api-inclusive]` | 124.413 ± 4.01912 (W 7.44129) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 62.2452 ± 0.621453 (W 2.27096) | 424.031 ± 81.42 (W 22.5259) | 🔵 colmat 6.81× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 51.1721 ± 3.57808 (W 1.8489) | 166.404 ± 13.8156 (W 21.5124) | 🔵 colmat 3.25× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n2048/b1 [api-inclusive]` | 72.5871 ± 1.04137 (W 1.93776) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1224.05 ± 140.112 (W 212.542) | 4102.33 ± 546.778 (W 182.311) | 🔵 colmat 3.35× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1380.38 ± 240.495 (W 172.025) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 894.008 ± 74.8172 (W 102.878) | 2122.07 ± 0.10222 (W 269.185) | 🔵 colmat 2.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 1044.79 ± 53.2596 (W 142.465) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.535658 ± 0.091204 (W 0.0109868) | 6.99738 ± 6.92349 (W 0.949371) | · | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 34.0265 ± 0.52089 (W 0.515894) | 58.367 ± 23.966 (W 13.9221) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 45.5526 ± 0.276354 (W 0.130006) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 890.064 ± 159.819 (W 58.7167) | 2107.91 ± 218.983 (W 52.0463) | 🔵 colmat 2.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 1928.11 ± 205.027 (W 445.275) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 182.658 ± 4.75077 (W 1.86788) | 44812.5 ± 668.517 (W 302.085) | 🔵 colmat 245.34× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 196.618 ± 2.03617 (W 3.60903) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 92.8755 ± 3.10248 (W 5.94006) | 673.773 ± 1.09108 (W 23.7746) | 🔵 colmat 7.25× faster than `lapack-openblas` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 120.226 ± 3.9689 (W 11.2144) | 966.32 ± 164.319 (W 30.5208) | 🔵 colmat 8.04× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 75.3661 ± 1.40997 (W 0.790114) | 571.57 ± 370.108 (W 45.9375) | 🔵 colmat 7.58× faster than `lapack-openblas` (marginal: spread 0.75 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 97.5816 ± 0.304257 (W 1.55383) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 115.893 ± 2.23951 (W 3.91672) | 1520.66 ± 169.185 (W 13.2952) | 🔵 colmat 13.12× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n2048/b1 [api-inclusive]` | 148.029 ± 0.689141 (W 3.12983) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 97.4326 ± 2.68483 (W 4.54146) | 529.043 ± 70.7347 (W 40.0052) | 🔵 colmat 5.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 79.603 ± 11.572 (W 3.99969) | 920.249 ± 113.793 (W 48.1038) | 🔵 colmat 11.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1 [api-inclusive]` | 96.3248 ± 0.945361 (W 0.928827) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1685.32 ± 210.474 (W 241.58) | 7770.24 ± 822.875 (W 1719.27) | 🔵 colmat 4.61× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 2638.65 ± 421.343 (W 325.925) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 1323.25 ± 157.622 (W 94.5192) | 1906.97 ± 85.825 (W 84.8626) | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 2008.22 ± 355.983 (W 394.459) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.715182 ± 0.125188 (W 0.0182182) | 3.54647 ± 2.3283 (W 0.0294886) | 🔵 colmat 4.96× faster than `lapack-openblas` (marginal: spread 0.87 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-tall, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.27085 ± 0.0506324 (W 0.0303028) | 4.05996 ± 0.0363403 (W 0.0658352) | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.26519 ± 0.0608897 (W 0.0612289) | 5.60854 ± 0.0803676 (W 0.0668192) | 🔵 colmat 1.72× faster than `lapack-openblas` |  |
| `lu/2048x128/b1` | 1.23726 ± 0.0109863 (W 0.00972702) | 1.62688 ± 0.00384595 (W 0.0315782) | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.27649 ± 0.00802142 (W 0.014767) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 6.48957 ± 0.0866482 (W 0.0315303) | 11.6278 ± 0.367754 (W 0.0793016) | 🔵 colmat 1.79× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 7.7904 ± 0.155557 (W 0.118229) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.1872 ± 0.0762417 (W 0.0261975) | 5.67401 ± 0.0297664 (W 0.060278) | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 9.53352 ± 0.23447 (W 0.27165) | 18.0491 ± 0.00708875 (W 0.252639) | 🔵 colmat 1.89× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 9.49366 ± 0.0199114 (W 0.149099) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.14317 ± 0.0646769 (W 0.0422237) | 8.35691 ± 0.0945274 (W 0.110757) | 🔵 colmat 2.02× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.15396 ± 0.0310399 (W 0.0502701) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.12991 ± 0.0528881 (W 0.0507629) | 1.41632 ± 0.0125738 (W 0.0273599) | 🔵 colmat 1.25× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.19415 ± 0.0330827 (W 0.0281918) | 2.63156 ± 0.0343286 (W 0.0160984) | 🔵 colmat 2.20× faster than `lapack-openblas` |  |
| `lu/2048x128/b1` | 1.10295 ± 0.00745715 (W 0.0157441) | 1.16586 ± 0.04876 (W 0.0584083) | 🔵 colmat 1.06× faster than `lapack-openblas` (marginal: spread 0.93 of the difference) | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.39641 ± 7.21249e-05 (W 0.0142051) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.0031 ± 0.0736296 (W 0.0703077) | 4.64482 ± 0.0186485 (W 0.0309573) | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.61475 ± 0.0300612 (W 0.0576143) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.41028 ± 0.154309 (W 0.0139352) | 2.1322 ± 0.135757 (W 0.0326581) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 6.17661 ± 0.12065 (W 0.0915515) | 10.7307 ± 0.00569292 (W 0.0722785) | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.78755 ± 0.291596 (W 0.0993885) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/2048x128/b1` | 4.16707 ± 0.00652801 (W 0.123001) | 5.41768 ± 0.0213794 (W 0.0448267) | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.15266 ± 0.0282779 (W 0.133235) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.962207 ± 0.0188939 (W 0.0152961) | 1.83655 ± 0.179745 (W 0.0239827) | 🔵 colmat 1.91× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.09945 ± 0.177796 (W 0.010707) | 3.86129 ± 0.343877 (W 0.0353856) | 🔵 colmat 3.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 1.32566 ± 0.00171544 (W 0.0186523) | 1.59287 ± 0.0315688 (W 21.2875) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.67676 ± 0.00489601 (W 0.0143776) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.36618 ± 0.0433216 (W 0.0142993) | 6.61741 ± 0.570302 (W 0.218194) | 🔵 colmat 1.97× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 4.93134 ± 0.0312704 (W 0.038018) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 2.64816 ± 0.0399784 (W 0.0579603) | 2.90619 ± 0.0105769 (W 0.0080722) | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 6.69153 ± 0.00309642 (W 0.0402233) | 13.7617 ± 0.907427 (W 0.309227) | 🔵 colmat 2.06× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 7.02107 ± 0.00677974 (W 0.0424492) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.66169 ± 0.239927 (W 0.0638919) | 7.24957 ± 0.588239 (W 0.0669818) | 🔵 colmat 1.56× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.78507 ± 0.157712 (W 0.0266965) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.69358 ± 0.103658 (W 0.0193303) | 3.32944 ± 0.926081 (W 0.032136) | 🔵 colmat 1.97× faster than `lapack-openblas` (marginal: spread 0.63 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.67898 ± 0.0879033 (W 0.00933513) | 5.82579 ± 0.668613 (W 0.0161719) | 🔵 colmat 3.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.65559 ± 0.0588426 (W 0.0123369) | 33.6268 ± 44.4248 (W 24.5334) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.94187 ± 0.00881974 (W 0.0106083) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 4.14384 ± 0.0328437 (W 0.0227122) | 9.31619 ± 0.573461 (W 0.0478612) | 🔵 colmat 2.25× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 5.78119 ± 0.0104701 (W 0.023368) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.25503 ± 0.24403 (W 0.00868896) | 3.71799 ± 0.11804 (W 0.00762487) | 🔵 colmat 1.14× faster than `lapack-openblas` (marginal: spread 0.78 of the difference) | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 7.66866 ± 0.162651 (W 0.0212308) | 15.6033 ± 0.0720697 (W 0.197169) | 🔵 colmat 2.03× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.03913 ± 0.287691 (W 0.0512041) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/2048x128/b1` | 5.07611 ± 0.118947 (W 0.028833) | 11.1168 ± 4.87597 (W 0.171324) | 🔵 colmat 2.19× faster than `lapack-openblas` (marginal: spread 0.83 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 5.18996 ± 0.0602603 (W 0.0471179) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.9796 ± 0.226923 (W 0.0169039) | 5.98965 ± 0.292522 (W 0.034622) | 🔵 colmat 1.51× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.97909 ± 0.179763 (W 0.0106052) | 11.5666 ± 1.09758 (W 0.0531698) | 🔵 colmat 2.91× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 2.34234 ± 0.183992 (W 0.0125283) | 3.27436 ± 0.446073 (W 0.0622414) | 🔵 colmat 1.40× faster than `lapack-openblas` (marginal: spread 0.68 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 2.84681 ± 0.330823 (W 0.027358) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/2048x128/b1` | 7.51557 ± 0.658864 (W 0.0667077) | 15.7266 ± 3.98996 (W 0.29455) | 🔵 colmat 2.09× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 9.52516 ± 0.383774 (W 0.0113775) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 4.7413 ± 0.352674 (W 0.013989) | 4.08548 ± 0.170108 (W 0.155091) | 🔴 colmat 1.16× slower than `lapack-openblas` (marginal: spread 0.80 of the difference) | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 11.6976 ± 0.0860202 (W 0.131242) | 18.3172 ± 0.0906681 (W 0.44673) | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 12.3061 ± 0.339209 (W 0.105493) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 7.22305 ± 0.125345 (W 0.107554) | 10.3268 ± 3.69656 (W 0.225157) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.40798 ± 0.152328 (W 0.0305954) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 1.62381 ± 0.00115612 (W 0.0246176) | 1.94446 ± 0.0115492 (W 0.0456914) | 🔵 colmat 1.20× faster than `lapack-openblas` |  |
| `lu/128x2048/b1 [api-inclusive]` | 1.65226 ± 0.0779408 (W 0.0375139) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/128x2048/b1` | 3.44145 ± 0.0365871 (W 0.0466051) | 8.91859 ± 0.0632097 (W 0.0814426) | 🔵 colmat 2.59× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 3.44947 ± 0.0576568 (W 0.0437342) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 3.24877 ± 0.00190141 (W 0.0557164) | 8.56851 ± 0.0746012 (W 0.0720826) | 🔵 colmat 2.64× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 9.90409 ± 0.0444226 (W 0.200534) | 27.5282 ± 0.115512 (W 0.125608) | 🔵 colmat 2.78× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.83028 ± 0.0442317 (W 0.20213) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.64855 ± 0.0767932 (W 0.0618364) | 13.1295 ± 0.174851 (W 0.0989518) | 🔵 colmat 2.82× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.66432 ± 0.0295231 (W 0.0779935) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.327206 ± 1.41421e-05 (W 0.0157986) | 1.74425 ± 0.0306778 (W 0.0185254) | 🔵 colmat 5.33× faster than `lapack-openblas` |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.548212 ± 0.00827386 (W 0.019256) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.757588 ± 0.0326026 (W 0.0314955) | 3.25877 ± 1.22154 (W 0.0448817) | 🔵 colmat 4.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.0678 ± 0.00650892 (W 0.0271173) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.693882 ± 0.0038608 (W 0.0328158) | 1.96834 ± 0.0299488 (W 0.0230254) | 🔵 colmat 2.84× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 6.26507 ± 0.0551692 (W 0.0791994) | 36.788 ± 0.203857 (W 0.108205) | 🔵 colmat 5.87× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.69298 ± 0.170645 (W 0.0597749) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.17288 ± 0.081721 (W 0.0901376) | 19.0208 ± 0.0314288 (W 0.0706786) | 🔵 colmat 4.56× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.21781 ± 0.0102057 (W 0.0792939) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.36881 ± 0.00101258 (W 0.0108105) | 73.9958 ± 102.557 (W 50.049) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.617939 ± 0.00128269 (W 0.0131019) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.76407 ± 0.0105847 (W 0.0206372) | 2.7525 ± 0.0517638 (W 0.00686288) | 🔵 colmat 3.60× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.1772 ± 0.0022882 (W 0.0122094) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.702343 ± 0.0124818 (W 0.0171638) | 3.78555 ± 1.98768 (W 0.0161443) | 🔵 colmat 5.39× faster than `lapack-openblas` (marginal: spread 0.65 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 6.63261 ± 0.00831275 (W 0.0581987) | 51.4483 ± 2.32984 (W 0.584751) | 🔵 colmat 7.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.89727 ± 0.0686799 (W 0.0311286) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.54205 ± 0.0178856 (W 0.0241743) | 27.4809 ± 3.5704 (W 0.65678) | 🔵 colmat 6.05× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.63534 ± 0.0544196 (W 0.0567038) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.488089 ± 0.000212132 (W 0.00746093) | 2.48768 ± 0.143978 (W 0.0191228) | 🔵 colmat 5.10× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.849491 ± 0.014664 (W 0.00624877) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.84155 ± 0.0139498 (W 0.00430929) | 4.31816 ± 0.00848316 (W 0.0229595) | 🔵 colmat 5.13× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.37415 ± 0.00126714 (W 0.0112355) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.761389 ± 0.00854963 (W 0.00468244) | 3.51221 ± 0.0330792 (W 0.0207173) | 🔵 colmat 4.61× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 7.60192 ± 0.0770258 (W 0.0313019) | 70.1464 ± 3.33211 (W 1.15401) | 🔵 colmat 9.23× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 8.19519 ± 0.0610877 (W 0.0387284) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 5.1387 ± 0.100744 (W 0.0314696) | 34.1961 ± 2.18322 (W 2.3199) | 🔵 colmat 6.65× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 5.33006 ± 0.0439905 (W 0.0399247) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.874162 ± 0.0118674 (W 0.00369069) | 5.86621 ± 0.446189 (W 0.0794247) | 🔵 colmat 6.71× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.40356 ± 0.0156483 (W 0.00468627) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 1.34001 ± 0.0448306 (W 0.0491141) | 9.41792 ± 0.699507 (W 0.212985) | 🔵 colmat 7.03× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 2.0304 ± 0.00167867 (W 0.0545067) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 1.27724 ± 0.0885269 (W 0.00480041) | 8.6246 ± 1.20507 (W 0.190204) | 🔵 colmat 6.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 11.7274 ± 0.0430741 (W 0.163821) | 95.9407 ± 3.8759 (W 0.504595) | 🔵 colmat 8.18× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 12.1413 ± 0.209117 (W 0.0629667) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 7.23398 ± 0.11797 (W 0.130609) | 44.2624 ± 1.41666 (W 1.55148) | 🔵 colmat 6.12× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.23771 ± 0.0727641 (W 0.131003) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 1T (CPU 0)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 11.4839 ± 0.330388 (W 0.211881) | 11.9847 ± 0.0768583 (W 0.186197) | · |  |
| `cholesky/n1023/b1 [api-inclusive]` | 16.6752 ± 0.697892 (W 0.129498) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 12.353 ± 0.239354 (W 0.223861) | 11.7393 ± 0.0378097 (W 0.226431) | 🔴 colmat 1.05× slower than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 10.9522 ± 0.0307818 (W 0.168421) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 259.384 ± 1.2862 (W 1.4186) | 213.46 ± 0.304288 (W 0.959888) | 🔴 colmat 1.22× slower than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 264.826 ± 2.0275 (W 1.58528) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 259.062 ± 0.701917 (W 0.914445) | 215.271 ± 0.818672 (W 0.828925) | 🔴 colmat 1.20× slower than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 262.415 ± 3.40645 (W 2.1797) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 108.531 ± 0.351306 (W 0.181407) | 443.065 ± 0.82093 (W 0.788579) | 🔵 colmat 4.08× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 104.632 ± 0.132015 (W 0.76076) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 111.009 ± 0.480227 (W 0.347821) | 473.255 ± 1.71088 (W 0.37787) | 🔵 colmat 4.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 106.749 ± 0.0174019 (W 0.387094) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 20.7997 ± 0.0102014 (W 0.209202) | 22.8425 ± 0.198894 (W 0.173876) | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 27.0946 ± 0.127773 (W 0.279722) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 21.7456 ± 0.235647 (W 0.290264) | 22.8356 ± 0.055358 (W 0.337282) | · |  |
| `lu/n1025/b1 [api-inclusive]` | 26.9574 ± 0.405022 (W 0.174259) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 96.2289 ± 0.211814 (W 0.597646) | 132.789 ± 0.00906582 (W 0.786989) | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 103.17 ± 0.610135 (W 0.452724) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 103.395 ± 0.00678186 (W 0.233223) | 132.433 ± 0.341232 (W 0.671933) | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 108.486 ± 1.9196 (W 0.846046) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 39.1379 ± 0.128624 (W 0.200514) | 51.9901 ± 0.0900762 (W 0.24485) | 🔵 colmat 1.33× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 41.7037 ± 0.089659 (W 0.143177) | 52.003 ± 0.0487677 (W 0.283883) | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `solve/n1023/b1` | 20.538 ± 0.133472 (W 0.187372) | 22.1935 ± 0.106357 (W 0.181901) | 🔵 colmat 1.08× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 27.5955 ± 0.00516329 (W 0.287577) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 21.678 ± 0.268613 (W 0.218557) | 21.9504 ± 0.0889031 (W 0.249683) | · |  |
| `solve/n1025/b1 [api-inclusive]` | 26.7479 ± 0.151097 (W 0.342056) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 455.598 ± 0.653355 (W 3.26143) | 462.041 ± 5.21698 (W 2.29521) | · |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 471.403 ± 2.33123 (W 3.08086) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 446.824 ± 9.02455 (W 2.70784) | 463.48 ± 1.59843 (W 6.04477) | · |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 462.67 ± 9.08752 (W 3.45135) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 194.744 ± 1.07319 (W 0.510436) | 179.244 ± 0.218807 (W 0.216041) | 🔴 colmat 1.09× slower than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 198.161 ± 2.89304 (W 2.11788) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 185.801 ± 0.10071 (W 0.4942) | 184.452 ± 0.50434 (W 1.53913) | · |  |
| `svd_values/n1025/b1 [api-inclusive]` | 185.528 ± 1.88608 (W 2.67453) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.107828 ± 0.00119713 (W 0.00395172) | 0.29766 ± 0.00715521 (W 0.0152984) | 🔵 colmat 2.76× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.111871 ± 0.000268701 (W 0.00469473) | 0.297946 ± 0.000148492 (W 0.0198456) | 🔵 colmat 2.66× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 16T (CPU 0-15)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 2.92254 ± 0.0907784 (W 0.136408) | 3.86945 ± 0.0866644 (W 0.0864481) | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 5.27819 ± 0.0659971 (W 0.0455985) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 3.01614 ± 0.0563988 (W 0.109597) | 3.92486 ± 0.0348201 (W 0.206171) | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 4.54212 ± 0.108895 (W 0.0714664) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 62.1453 ± 0.38431 (W 0.616038) | 122.8 ± 0.684252 (W 0.416355) | 🔵 colmat 1.98× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 64.7398 ± 0.991683 (W 1.92624) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 60.7718 ± 0.425228 (W 2.02782) | 124.796 ± 1.121 (W 0.562195) | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 62.7051 ± 0.0301433 (W 1.84755) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 19.9974 ± 0.743554 (W 0.0628178) | 1769.95 ± 0.757818 (W 4.61116) | 🔵 colmat 88.51× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 25.2744 ± 0.0366812 (W 0.14598) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 17.7529 ± 0.0588822 (W 0.121791) | 1788.14 ± 20.2918 (W 2.96066) | 🔵 colmat 100.72× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 22.932 ± 0.456495 (W 0.226678) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 7.37992 ± 0.000863377 (W 0.42416) | 10.59 ± 0.600377 (W 0.634335) | 🔵 colmat 1.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1023/b1 [api-inclusive]` | 14.0558 ± 0.0565289 (W 0.540834) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 7.50405 ± 0.0102453 (W 0.266809) | 10.1168 ± 0.0154701 (W 0.262444) | 🔵 colmat 1.35× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 14.6016 ± 0.162727 (W 0.377122) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 15.9674 ± 0.0901215 (W 0.165493) | 67.3694 ± 0.171629 (W 2.40959) | 🔵 colmat 4.22× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 25.8378 ± 0.0894886 (W 0.182967) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 16.6405 ± 0.116888 (W 0.306655) | 66.4268 ± 0.510676 (W 0.588094) | 🔵 colmat 3.99× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 24.5712 ± 0.881806 (W 0.236994) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1023/b1` | 10.3104 ± 0.75883 (W 0.0815804) | 27.3788 ± 0.223566 (W 0.28182) | 🔵 colmat 2.66× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n1025/b1` | 10.7959 ± 1.28972 (W 0.207419) | 27.7638 ± 0.366629 (W 0.47004) | 🔵 colmat 2.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 6.48346 ± 0.0887405 (W 0.082859) | 9.21332 ± 0.161944 (W 0.148605) | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.6837 ± 0.152079 (W 0.347622) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 6.43562 ± 0.252227 (W 0.142401) | 9.26691 ± 0.0154029 (W 0.117655) | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 14.6101 ± 0.403737 (W 0.382559) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 147.961 ± 0.469643 (W 2.0076) | 282.053 ± 1.3677 (W 0.987031) | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 160.734 ± 0.601102 (W 1.23319) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 149.999 ± 0.853662 (W 1.4818) | 282.493 ± 4.66725 (W 1.41333) | 🔵 colmat 1.88× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 163.747 ± 0.84267 (W 1.38918) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 77.8722 ± 0.0964642 (W 0.49219) | 111.883 ± 0.405338 (W 0.376674) | 🔵 colmat 1.44× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 79.3014 ± 2.0005 (W 1.67408) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 77.403 ± 0.182398 (W 0.633698) | 113.197 ± 2.53929 (W 0.245761) | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 82.1144 ± 4.81664 (W 5.71052) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.111294 ± 0.000234052 (W 0.00796303) | 0.293307 ± 0.0130426 (W 0.0108391) | 🔵 colmat 2.64× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n1025/b1` | 0.108269 ± 0.00857933 (W 0.00649854) | 0.295757 ± 1.41421e-05 (W 0.0163858) | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-boundary, f64, f order, 32T (CPU 0-31)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.66184 ± 0.451764 (W 0.15668) | 4.9687 ± 0.0458304 (W 0.0402568) | 🔵 colmat 1.36× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 5.92508 ± 0.720658 (W 0.19206) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 3.47536 ± 0.0282235 (W 0.054189) | 4.67533 ± 0.412615 (W 0.151747) | 🔵 colmat 1.35× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 6.52797 ± 2.06323 (W 0.246758) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 65.6713 ± 0.538203 (W 2.82701) | 138.972 ± 7.90523 (W 1.25744) | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 67.9963 ± 2.29236 (W 2.91996) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 66.3514 ± 0.0871389 (W 2.25912) | 142.567 ± 2.8133 (W 0.722344) | 🔵 colmat 2.15× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 71.5312 ± 0.790283 (W 3.16955) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 22.4526 ± 0.538756 (W 0.0622752) | 2062.17 ± 4.6817 (W 2.06569) | 🔵 colmat 91.85× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 27.644 ± 0.676604 (W 0.364764) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 18.972 ± 0.104242 (W 0.106184) | 2087.22 ± 8.39044 (W 2.25185) | 🔵 colmat 110.02× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 24.4487 ± 0.270604 (W 0.156736) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 9.70596 ± 0.160655 (W 0.266056) | 12.3022 ± 2.15447 (W 0.626056) | 🔵 colmat 1.27× faster than `lapack-openblas` (marginal: spread 0.89 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 13.3718 ± 0.140021 (W 0.137598) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 9.30891 ± 0.604793 (W 0.372358) | 13.9013 ± 0.676783 (W 0.266896) | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.8019 ± 0.20832 (W 0.172179) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 15.895 ± 0.0328189 (W 0.26193) | 93.7774 ± 2.14691 (W 6.02143) | 🔵 colmat 5.90× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 25.5402 ± 0.0435578 (W 0.172413) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 16.126 ± 0.849522 (W 0.12073) | 95.7204 ± 1.65799 (W 8.04408) | 🔵 colmat 5.94× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 24.5002 ± 0.244293 (W 0.261573) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 11.1769 ± 0.504894 (W 0.232071) | 33.6121 ± 3.45265 (W 1.47408) | 🔵 colmat 3.01× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n1025/b1` | 13.2489 ± 1.51439 (W 0.0739065) | 30.6726 ± 0.07704 (W 0.930202) | 🔵 colmat 2.32× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 7.9668 ± 0.689573 (W 0.0838184) | 12.3408 ± 0.613463 (W 0.529846) | 🔵 colmat 1.55× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1 [api-inclusive]` | 15.2549 ± 0.214894 (W 0.193024) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 8.03002 ± 0.5218 (W 0.11474) | 13.5981 ± 1.36917 (W 0.362705) | 🔵 colmat 1.69× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 15.0673 ± 0.201583 (W 0.175078) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 169.104 ± 8.51501 (W 3.76061) | 294.631 ± 1.6305 (W 8.03627) | 🔵 colmat 1.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 176.077 ± 0.310346 (W 1.9146) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 176.594 ± 4.92187 (W 2.69423) | 299.67 ± 3.03604 (W 5.34073) | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 177.898 ± 2.05302 (W 1.20534) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 102.105 ± 5.08954 (W 4.12747) | 129.742 ± 0.146725 (W 0.410629) | 🔵 colmat 1.27× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/n1023/b1 [api-inclusive]` | 104.849 ± 0.0280714 (W 8.18018) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 98.7063 ± 0.126671 (W 3.29267) | 120.829 ± 1.28375 (W 2.60715) | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 97.691 ± 0.285027 (W 2.09823) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.120617 ± 0.00202657 (W 0.005751) | 0.283057 ± 0.00191979 (W 0.0174257) | 🔵 colmat 2.35× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.117872 ± 0.0138565 (W 0.00743256) | 0.299459 ± 0.000998435 (W 0.00894484) | 🔵 colmat 2.54× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-boundary, f64, f order, 64T (CPU 0-63)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 4.65024 ± 0.0530613 (W 0.0176474) | 7.59347 ± 0.440771 (W 0.0542175) | 🔵 colmat 1.63× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 6.71564 ± 0.0435684 (W 0.0391348) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 4.49554 ± 0.116262 (W 0.0710695) | 7.40877 ± 0.126861 (W 0.0921695) | 🔵 colmat 1.65× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 6.03093 ± 0.0253915 (W 0.217236) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 96.3986 ± 0.212563 (W 0.334172) | 198.634 ± 3.54648 (W 2.88197) | 🔵 colmat 2.06× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 100.642 ± 4.77966 (W 6.27121) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1025/b1` | 96.5186 ± 1.6906 (W 0.620028) | 202.501 ± 2.5258 (W 3.8103) | 🔵 colmat 2.10× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 103.283 ± 3.37582 (W 5.32019) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 33.3223 ± 0.728635 (W 0.168085) | 2559.41 ± 0.769125 (W 4.42587) | 🔵 colmat 76.81× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 37.5377 ± 0.842581 (W 0.0711421) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 29.0601 ± 0.535225 (W 0.0819243) | 2579.74 ± 40.1764 (W 3.90146) | 🔵 colmat 88.77× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 33.5668 ± 0.490137 (W 0.128502) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 11.7123 ± 0.750162 (W 0.276466) | 33.0663 ± 1.68136 (W 0.459659) | 🔵 colmat 2.82× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 14.8378 ± 0.00215526 (W 0.120517) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 11.6579 ± 1.7017 (W 0.561254) | 33.5296 ± 0.515038 (W 0.579063) | 🔵 colmat 2.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.7116 ± 0.240954 (W 0.106142) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 18.8813 ± 0.0903605 (W 0.232946) | 117.648 ± 0.49176 (W 1.68834) | 🔵 colmat 6.23× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 28.123 ± 1.20575 (W 1.6206) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1025/b1` | 20.0888 ± 3.00264 (W 0.51063) | 117.5 ± 4.04684 (W 2.02322) | 🔵 colmat 5.85× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 28.5145 ± 1.58938 (W 0.491609) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n1023/b1` | 17.9862 ± 4.45471 (W 0.671895) | 47.9085 ± 3.75524 (W 0.496343) | 🔵 colmat 2.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 16.7257 ± 2.9 (W 0.866501) | 50.7269 ± 0.260494 (W 0.56909) | 🔵 colmat 3.03× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 10.5325 ± 0.378096 (W 0.231851) | 34.6816 ± 0.238371 (W 2.42277) | 🔵 colmat 3.29× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1023/b1 [api-inclusive]` | 16.899 ± 0.110505 (W 0.0936034) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 10.3626 ± 0.277926 (W 0.199501) | 35.106 ± 0.285138 (W 1.78351) | 🔵 colmat 3.39× faster than `lapack-openblas` |  |
| `solve/n1025/b1 [api-inclusive]` | 16.3964 ± 0.178373 (W 0.114612) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 206.513 ± 9.02026 (W 4.08265) | 401.244 ± 6.20969 (W 4.19765) | 🔵 colmat 1.94× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 215.929 ± 2.10259 (W 2.83684) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 224.994 ± 4.2058 (W 3.31303) | 401.59 ± 4.29374 (W 4.71208) | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 223.262 ± 3.97116 (W 2.27518) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 136.232 ± 3.54397 (W 1.52228) | 160.677 ± 1.50349 (W 4.27199) | 🔵 colmat 1.18× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 138.672 ± 10.816 (W 9.79739) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n1025/b1` | 135.142 ± 2.16052 (W 1.51892) | 164.202 ± 3.12419 (W 1.04737) | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 134.77 ± 2.08395 (W 4.88374) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.14886 ± 0.00518592 (W 0.00693987) | 0.284656 ± 0.00310278 (W 0.00999643) | 🔵 colmat 1.91× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.144432 ± 0.00240841 (W 0.0108133) | 0.306707 ± 0.0111794 (W 0.00957166) | 🔵 colmat 2.12× faster than `lapack-openblas` | `!` between-start range over 5% |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 6.54209 ± 0.50841 (W 0.0239661) | 12.9164 ± 0.527848 (W 0.266003) | 🔵 colmat 1.97× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 9.23311 ± 0.158363 (W 0.0758822) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 6.29152 ± 0.0689224 (W 0.0304589) | 13.6475 ± 2.48255 (W 0.502923) | 🔵 colmat 2.17× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 7.91422 ± 0.480727 (W 0.0498503) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1023/b1` | 170.654 ± 2.37632 (W 1.99912) | 347.447 ± 1.86511 (W 4.69937) | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 188.516 ± 0.226385 (W 4.39181) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 176.165 ± 0.892497 (W 2.58115) | 339.68 ± 9.50564 (W 7.08426) | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 192.223 ± 0.423099 (W 2.42503) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 58.1726 ± 1.7218 (W 0.25079) | 3653.01 ± 125.063 (W 5.05216) | 🔵 colmat 62.80× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 59.4432 ± 0.838389 (W 0.433938) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 57.249 ± 1.67239 (W 1.28817) | 3713.66 ± 68.8881 (W 8.55001) | 🔵 colmat 64.87× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 52.9226 ± 0.633668 (W 0.647167) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 18.8405 ± 0.10347 (W 0.120975) | 87.7295 ± 20.5903 (W 1.17057) | 🔵 colmat 4.66× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 22.2625 ± 0.243364 (W 0.565968) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 18.8008 ± 0.242509 (W 0.298117) | 102.166 ± 4.3654 (W 0.763324) | 🔵 colmat 5.43× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 21.0009 ± 0.810595 (W 0.414151) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1023/b1` | 26.4198 ± 1.73972 (W 0.732084) | 208.787 ± 1.43246 (W 17.4706) | 🔵 colmat 7.90× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 34.9197 ± 0.908991 (W 0.463231) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 24.263 ± 1.16293 (W 0.367246) | 219.746 ± 1.3943 (W 12.0849) | 🔵 colmat 9.06× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 31.4996 ± 1.00984 (W 0.734835) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 22.9862 ± 0.691658 (W 0.175954) | 92.1816 ± 2.50487 (W 1.04044) | 🔵 colmat 4.01× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 29.1294 ± 4.92788 (W 2.23085) | 93.5207 ± 4.26252 (W 1.26318) | 🔵 colmat 3.21× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 17.8165 ± 1.42673 (W 1.48529) | 116.389 ± 25.0385 (W 7.46759) | 🔵 colmat 6.53× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1 [api-inclusive]` | 22.6258 ± 0.27309 (W 0.632314) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 17.3284 ± 0.147543 (W 0.124176) | 108.147 ± 6.65974 (W 9.18653) | 🔵 colmat 6.24× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 21.8804 ± 0.21927 (W 0.388119) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 312.859 ± 5.58011 (W 4.25783) | 621.473 ± 25.2827 (W 25.1048) | 🔵 colmat 1.99× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 315.644 ± 2.09438 (W 7.13079) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 311.099 ± 1.79083 (W 3.14578) | 664.059 ± 41.857 (W 24.9786) | 🔵 colmat 2.13× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 324.574 ± 0.364784 (W 8.68599) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 201.479 ± 1.8465 (W 4.33345) | 318.443 ± 2.96622 (W 3.33395) | 🔵 colmat 1.58× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 196.888 ± 0.586789 (W 3.83064) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 220.785 ± 30.9708 (W 11.2266) | 302.349 ± 28.4641 (W 27.7418) | 🔵 colmat 1.37× faster than `lapack-openblas` (marginal: spread 0.73 of the difference) | `!` between-start range over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 208.406 ± 13.3679 (W 7.12323) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.189752 ± 0.0319294 (W 0.0191852) | 0.284641 ± 0.000163342 (W 0.00346927) | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.184047 ± 0.016407 (W 0.0132869) | 0.292636 ± 0.00168009 (W 0.012486) | 🔵 colmat 1.59× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

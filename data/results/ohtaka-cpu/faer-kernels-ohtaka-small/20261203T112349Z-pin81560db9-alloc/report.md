# `faer-kernels-ohtaka-small` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `96fcdf96fb294defa48af48c540ec1a69b0f4849`
- toolkit commit: `4a0c251c8f714bb3bfebd77c887811c38d5181f4`
- measured binary SHA-256: `a07dd556ba10319994f29d9734d54b662f8c5bb185e5f5b4508bdfd28b5e6f49`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `0-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-03T13:16:53.407129Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-small --vendor openblas --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560db9-alloc --reps 5 --aa 2 --prime-ms 250`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-small/20261203T112349Z-pin81560db9-alloc/`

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
- hostname: `c18u04n2`
- CPU sets: 1T -> `0`, 16T -> `0-15`, 32T -> `0-31`, 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 1T: **allocated**, process allowed `0` (1 CPUs, per NUMA node 1/0/0/0/0/0/0/0, 10 cell(s) reported); matches the declaration
  - 16T: **allocated**, process allowed `0-15` (16 CPUs, per NUMA node 16/0/0/0/0/0/0/0, 10 cell(s) reported); matches the declaration
  - 32T: **allocated**, process allowed `0-31` (32 CPUs, per NUMA node 16/16/0/0/0/0/0/0, 10 cell(s) reported); matches the declaration
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 10 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 10 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.

Every timed cell matches a successful verification census, including operation variants.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 2.00%, worst 176.33% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 161 of 610 engine cells exceed 5% and carry `!`; median within-process relative SD 0.95%. A cell whose `±`, `!` or `p` is as large as the difference you are reading is not evidence of a regression.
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

## gemm-ohtaka, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 494.19 ± 8.6982 (W 3.17203) | 406.621 ± 0.0045368 (W 1.26149) | 🔴 colmat 1.22× slower than `lapack-openblas` |  |

## gemm-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 46.2833 ± 2.25677 (W 0.250898) | 60.2204 ± 0.0583957 (W 0.439327) | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5% |

## gemm-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 38.9219 ± 8.59231 (W 0.0981105) | 75.1358 ± 24.2982 (W 3.90884) | 🔵 colmat 1.93× faster than `lapack-openblas` (marginal: spread 0.91 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 29.2147 ± 4.30432 (W 0.150024) | 76.2538 ± 13.843 (W 3.21795) | 🔵 colmat 2.61× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## gemm-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 41.0255 ± 0.335379 (W 0.277629) | 150.103 ± 25.1015 (W 67.1227) | 🔵 colmat 3.66× faster than `lapack-openblas` (marginal: spread 0.62 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 158.401 ± 3.39722 (W 2.01308) | 78.5115 ± 0.186891 (W 0.95264) | 🔴 colmat 2.02× slower than `lapack-openblas` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 137.465 ± 0.328255 (W 0.324567) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 2666.7 ± 36.3622 (W 10.8469) | 2823.97 ± 10.0977 (W 9.65253) | 🔵 colmat 1.06× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 2712.67 ± 13.6569 (W 16.8866) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 3220.44 ± 49.52 (W 10.627) | 41598.2 ± 65.449 (W 39.373) | 🔵 colmat 12.92× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 3222.37 ± 1.85837 (W 37.279) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 976.86 ± 3.27745 (W 6.08613) | 1040.66 ± 0.819476 (W 3.15733) | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 982.128 ± 9.42255 (W 7.08374) | 1356.44 ± 10.1524 (W 5.59304) | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `lu/n2048/b1` | 174.818 ± 1.40624 (W 0.392651) | 181.514 ± 0.744509 (W 1.03825) | · |  |
| `lu/n2048/b1 [api-inclusive]` | 200.759 ± 0.606627 (W 0.725641) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 1019.75 ± 3.63297 (W 3.8258) | 2161.66 ± 22.8742 (W 7.67554) | 🔵 colmat 2.12× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 1024.38 ± 5.97145 (W 4.0418) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 386.311 ± 0.468723 (W 0.746403) | 792.101 ± 24.9153 (W 2.53045) | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 164.797 ± 0.62304 (W 0.435046) | 160.211 ± 0.210558 (W 0.31764) | · |  |
| `solve/n2048/b1 [api-inclusive]` | 189.053 ± 0.507268 (W 1.02546) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 7162.02 ± 76.6449 (W 21.1239) | 9157.53 ± 100.463 (W 27.3014) | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `svd_thin/n2048/b1 [api-inclusive]` | 7199.94 ± 30.0342 (W 60.4163) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 5040.73 ± 24.0573 (W 11.8722) | 5842.19 ± 52.8466 (W 15.1292) | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 5012.65 ± 20.2127 (W 13.655) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 1.90505 ± 0.0176975 (W 0.0226389) | 3.03184 ± 0.0346419 (W 0.0264689) | 🔵 colmat 1.59× faster than `lapack-openblas` |  |

## linalg-ohtaka, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 16.8376 ± 0.0206751 (W 0.751809) | 17.9399 ± 1.14799 (W 0.291276) | · | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 29.8411 ± 0.245539 (W 0.89579) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 260.432 ± 0.0956093 (W 3.59464) | 1160.01 ± 21.9473 (W 4.5063) | 🔵 colmat 4.45× faster than `lapack-openblas` |  |
| `eigh/n2048/b1 [api-inclusive]` | 276.771 ± 0.454069 (W 1.00612) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 179.628 ± 1.61687 (W 44.7304) | 38749.5 ± 109.756 (W 41.313) | 🔵 colmat 215.72× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 202.929 ± 0.223505 (W 13.7427) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 113.842 ± 3.87326 (W 1.25325) | 541.788 ± 3.83513 (W 1.92961) | 🔵 colmat 4.76× faster than `lapack-openblas` |  |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 111.968 ± 3.24981 (W 1.35085) | 743.743 ± 2.97942 (W 3.20296) | 🔵 colmat 6.64× faster than `lapack-openblas` |  |
| `lu/n2048/b1` | 42.7852 ± 1.27545 (W 1.10564) | 55.5732 ± 2.46778 (W 0.454919) | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 68.3989 ± 0.0257019 (W 0.810677) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 77.5099 ± 0.369299 (W 1.56935) | 1160.6 ± 1.08271 (W 4.89711) | 🔵 colmat 14.97× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 107.705 ± 1.21048 (W 0.777331) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 37.6439 ± 0.0721843 (W 0.528101) | 416.348 ± 1.54809 (W 4.06019) | 🔵 colmat 11.06× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 40.7647 ± 0.476224 (W 1.01352) | 57.8374 ± 0.815887 (W 0.931085) | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 70.367 ± 1.28271 (W 0.98321) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 749.899 ± 4.64955 (W 24.7092) | 4293.64 ± 53.9625 (W 11.4397) | 🔵 colmat 5.73× faster than `lapack-openblas` |  |
| `svd_thin/n2048/b1 [api-inclusive]` | 772.074 ± 15.2744 (W 30.0988) | - | - | `*` one row has no measurement here |
| `svd_values/n2048/b1` | 370.902 ± 2.9077 (W 27.3575) | 2443.15 ± 85.5075 (W 15.0729) | 🔵 colmat 6.59× faster than `lapack-openblas` |  |
| `svd_values/n2048/b1 [api-inclusive]` | 412.842 ± 9.86695 (W 24.8806) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 0.350136 ± 0.0108039 (W 0.00505189) | 3.02431 ± 0.0456105 (W 0.0193166) | 🔵 colmat 8.64× faster than `lapack-openblas` |  |

## linalg-ohtaka, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 17.5134 ± 0.666976 (W 1.84404) | 24.5429 ± 6.88801 (W 0.848575) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 29.7401 ± 0.303634 (W 0.937764) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 266.395 ± 0.408557 (W 5.98408) | 1073.53 ± 57.1566 (W 5.41843) | 🔵 colmat 4.03× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 270.46 ± 7.00316 (W 5.78609) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n2048/b1` | 120.542 ± 12.7248 (W 26.5625) | 37121.9 ± 555.802 (W 23.4659) | 🔵 colmat 307.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 167.754 ± 12.1324 (W 19.5354) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 79.3125 ± 4.0735 (W 0.396899) | 531.136 ± 18.0836 (W 7.33978) | 🔵 colmat 6.70× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 73.3199 ± 4.4758 (W 3.66862) | 689.48 ± 12.9189 (W 4.47854) | 🔵 colmat 9.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n2048/b1` | 42.5798 ± 0.600498 (W 2.12757) | 93.4357 ± 3.4638 (W 1.19495) | 🔵 colmat 2.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 65.5293 ± 0.220071 (W 0.789405) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 80.32 ± 1.3853 (W 2.05491) | 1019.66 ± 8.02075 (W 3.73036) | 🔵 colmat 12.69× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 103.668 ± 0.261899 (W 4.04601) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 38.8975 ± 1.29279 (W 0.850316) | 348.18 ± 3.32939 (W 28.6197) | 🔵 colmat 8.95× faster than `lapack-openblas` |  |
| `solve/n2048/b1` | 39.5184 ± 1.20607 (W 1.65062) | 95.3687 ± 0.146092 (W 1.70907) | 🔵 colmat 2.41× faster than `lapack-openblas` |  |
| `solve/n2048/b1 [api-inclusive]` | 67.1499 ± 2.02837 (W 1.13914) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1222.42 ± 11.0994 (W 113.022) | 3770.28 ± 386.945 (W 199.437) | 🔵 colmat 3.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 979.573 ± 92.6031 (W 187.705) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 642.693 ± 46.2989 (W 59.4574) | 1834.54 ± 52.2551 (W 111.834) | 🔵 colmat 2.85× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 720.95 ± 74.5407 (W 67.0814) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.418834 ± 0.0137935 (W 0.0119983) | 2.96338 ± 0.073095 (W 0.0105442) | 🔵 colmat 7.08× faster than `lapack-openblas` |  |

## linalg-ohtaka, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 21.9004 ± 0.603996 (W 0.359327) | 28.7294 ± 2.5644 (W 2.20573) | 🔵 colmat 1.31× faster than `lapack-openblas` | `!` between-start range over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 35.7091 ± 0.0373062 (W 1.45069) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 402.329 ± 0.708104 (W 5.94334) | 1519.19 ± 119.778 (W 17.182) | 🔵 colmat 3.78× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 541.498 ± 32.5109 (W 90.2752) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 106.174 ± 2.74184 (W 6.07056) | 40747.2 ± 1204.57 (W 26.0979) | 🔵 colmat 383.78× faster than `lapack-openblas` |  |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 123.577 ± 7.29101 (W 5.12041) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 64.9256 ± 2.67905 (W 0.570795) | 541.286 ± 14.6973 (W 8.94422) | 🔵 colmat 8.34× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 63.1341 ± 5.37775 (W 1.19864) | 742.062 ± 79.0963 (W 26.9836) | 🔵 colmat 11.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 48.7125 ± 0.98465 (W 1.84398) | 138.222 ± 65.7454 (W 125.143) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 73.277 ± 0.318804 (W 1.32474) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 94.1218 ± 1.24021 (W 4.77808) | 1274.17 ± 12.2987 (W 16.4772) | 🔵 colmat 13.54× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 120.273 ± 6.01105 (W 5.94967) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/n2048/b1` | 58.9777 ± 3.57102 (W 2.46959) | 470.392 ± 11.1966 (W 3.76058) | 🔵 colmat 7.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 47.5076 ± 1.83955 (W 1.1645) | 178.541 ± 4.84431 (W 27.6333) | 🔵 colmat 3.76× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n2048/b1 [api-inclusive]` | 73.3426 ± 1.14828 (W 1.42808) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 1304.2 ± 48.1886 (W 52.0618) | 3700.79 ± 275.46 (W 447.148) | 🔵 colmat 2.84× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 1487.72 ± 61.2452 (W 260.137) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 829.48 ± 23.5353 (W 70.8133) | 1973.06 ± 386.691 (W 64.0915) | 🔵 colmat 2.38× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 991.559 ± 18.7524 (W 180.715) | - | - | `*` one row has no measurement here |
| `triangular_solve/n2048/b1` | 0.515594 ± 0.101859 (W 0.00696516) | 2.30056 ± 0.02033 (W 0.0332595) | 🔵 colmat 4.46× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 32.9818 ± 0.193811 (W 0.186562) | 49.0224 ± 4.10446 (W 1.8452) | 🔵 colmat 1.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 45.082 ± 0.625666 (W 1.61157) | - | - | `*` one row has no measurement here |
| `eigh/n2048/b1` | 799.904 ± 11.6826 (W 95.5269) | 1917.53 ± 284.524 (W 118.575) | 🔵 colmat 2.40× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n2048/b1 [api-inclusive]` | 1997.96 ± 400.838 (W 462.056) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n2048/b1` | 182.435 ± 12.7993 (W 3.74103) | 42824.3 ± 1027.47 (W 562.968) | 🔵 colmat 234.74× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n2048/b1 [api-inclusive]` | 193.449 ± 1.97791 (W 2.16715) | - | - | `*` one row has no measurement here |
| `householder_apply/n2048/b1 [block(basis=2048,target=2048)]` | 127.993 ± 0.590666 (W 1.84739) | 640.79 ± 67.5005 (W 22.0558) | 🔵 colmat 5.01× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n2048/b1 [sequence(basis=2048,target=2048)]` | 146.904 ± 23.5397 (W 7.98015) | 1040.29 ± 13.409 (W 26.4926) | 🔵 colmat 7.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1` | 76.2295 ± 4.20733 (W 2.24789) | 792.958 ± 94.2019 (W 56.7403) | 🔵 colmat 10.40× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 95.3683 ± 0.73827 (W 1.57137) | - | - | `*` one row has no measurement here |
| `qr/n2048/b1` | 104.022 ± 2.5044 (W 2.21492) | 1426.09 ± 39.5736 (W 19.8477) | 🔵 colmat 13.71× faster than `lapack-openblas` |  |
| `qr/n2048/b1 [api-inclusive]` | 143.058 ± 1.94096 (W 3.20288) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 101.044 ± 0.91922 (W 6.20834) | 573.676 ± 116.306 (W 29.1021) | 🔵 colmat 5.68× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1` | 71.6647 ± 1.03415 (W 0.586103) | 550.013 ± 347.505 (W 44.7262) | 🔵 colmat 7.67× faster than `lapack-openblas` (marginal: spread 0.73 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n2048/b1 [api-inclusive]` | 93.7859 ± 0.800824 (W 1.14051) | - | - | `*` one row has no measurement here |
| `svd_thin/n2048/b1` | 2024.32 ± 208.984 (W 277.707) | 6073.11 ± 460.355 (W 995.763) | 🔵 colmat 3.00× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n2048/b1 [api-inclusive]` | 2466.11 ± 135.988 (W 428.645) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n2048/b1` | 1344.93 ± 152.429 (W 115.773) | 3631.88 ± 883.506 (W 248.711) | 🔵 colmat 2.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n2048/b1 [api-inclusive]` | 1898.79 ± 284.061 (W 303.421) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n2048/b1` | 0.683525 ± 0.0415072 (W 0.0294858) | 1.72119 ± 0.311169 (W 0.0290745) | 🔵 colmat 2.52× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-tall, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.2182 ± 0.0788573 (W 0.01615) | 3.9193 ± 0.00705622 (W 0.0302339) | 🔵 colmat 1.22× faster than `lapack-openblas` |  |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 3.16293 ± 0.00680802 (W 0.0027928) | 5.3764 ± 0.00968383 (W 0.00825944) | 🔵 colmat 1.70× faster than `lapack-openblas` |  |
| `lu/2048x128/b1` | 1.1948 ± 0.00842376 (W 0.00952188) | 1.57272 ± 0.00215314 (W 0.0026928) | 🔵 colmat 1.32× faster than `lapack-openblas` |  |
| `lu/2048x128/b1 [api-inclusive]` | 1.26348 ± 0.00495823 (W 0.0122392) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 6.24291 ± 0.00803344 (W 0.00956419) | 10.9252 ± 0.00978919 (W 0.0467665) | 🔵 colmat 1.75× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 8.02355 ± 0.220787 (W 0.108521) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 3.10466 ± 0.0705608 (W 0.0316151) | 5.538 ± 0.042606 (W 0.0538829) | 🔵 colmat 1.78× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 8.90819 ± 0.0928346 (W 0.0240517) | 17.3004 ± 0.0195161 (W 0.0977211) | 🔵 colmat 1.94× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 9.06313 ± 0.0591063 (W 0.0622208) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 3.93666 ± 0.0302147 (W 0.0111462) | 7.98208 ± 0.019992 (W 0.0670892) | 🔵 colmat 2.03× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 3.9571 ± 0.00932957 (W 0.00676205) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.13427 ± 0.100564 (W 0.0465855) | 1.40161 ± 0.00893359 (W 0.0192076) | 🔵 colmat 1.24× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.14905 ± 0.0813993 (W 0.0474726) | 2.51543 ± 0.00756604 (W 0.00609825) | 🔵 colmat 2.19× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 1.11156 ± 0.0395527 (W 0.0165829) | 1.32796 ± 0.0719354 (W 0.0135841) | 🔵 colmat 1.19× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.3684 ± 0.0455815 (W 0.00811081) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.04464 ± 0.0566753 (W 0.031614) | 4.54727 ± 0.0824854 (W 0.0163655) | 🔵 colmat 1.49× faster than `lapack-openblas` |  |
| `qr/2048x128/b1 [api-inclusive]` | 4.73697 ± 0.41568 (W 0.0915003) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 2.33748 ± 0.0957182 (W 0.0584426) | 1.96782 ± 0.00915279 (W 0.0276064) | 🔴 colmat 1.19× slower than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1` | 6.09128 ± 0.107252 (W 0.0537155) | 10.589 ± 0.111354 (W 0.0506421) | 🔵 colmat 1.74× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.47863 ± 0.252412 (W 0.0828814) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/2048x128/b1` | 4.25184 ± 0.0199213 (W 0.0727181) | 5.27952 ± 0.00432184 (W 0.0879255) | 🔵 colmat 1.24× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.37981 ± 0.281443 (W 0.0698655) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 0.891161 ± 0.0154581 (W 0.0154632) | 2.04217 ± 0.389914 (W 0.0296524) | 🔵 colmat 2.29× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 0.909115 ± 0.0112918 (W 0.0147337) | 3.54327 ± 0.18559 (W 0.0108061) | 🔵 colmat 3.90× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1` | 1.28614 ± 0.00485287 (W 0.00769451) | 2.40629 ± 1.12815 (W 42.4766) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.6323 ± 0.0105543 (W 0.00575012) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.25602 ± 0.249159 (W 0.0166072) | 6.88009 ± 0.58123 (W 0.165564) | 🔵 colmat 2.11× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 4.86859 ± 0.183274 (W 0.0221778) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 2.61149 ± 0.0211828 (W 0.0249985) | 2.88535 ± 0.100194 (W 0.0270983) | 🔵 colmat 1.10× faster than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 6.44081 ± 0.223244 (W 0.0685185) | 13.8577 ± 1.45314 (W 0.145631) | 🔵 colmat 2.15× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 6.66974 ± 0.0503262 (W 0.0789865) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 4.40731 ± 0.281678 (W 0.0562971) | 6.93228 ± 0.263711 (W 0.11378) | 🔵 colmat 1.57× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 4.40385 ± 0.234 (W 0.0784729) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-tall, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 1.55491 ± 0.0642916 (W 0.00893321) | 3.07291 ± 0.204458 (W 0.031764) | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 1.64938 ± 0.0490626 (W 0.00884952) | 4.98728 ± 0.514943 (W 0.0199384) | 🔵 colmat 3.02× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 1.59872 ± 0.0017713 (W 0.00596228) | 1.94757 ± 0.143807 (W 9.39367) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 1.93362 ± 0.00634133 (W 0.00704108) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 3.96265 ± 0.19772 (W 0.0401448) | 9.78697 ± 0.0840085 (W 0.0697018) | 🔵 colmat 2.47× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 5.5685 ± 0.209028 (W 0.0201526) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr_factor/2048x128/b1` | 3.03238 ± 0.0377892 (W 0.0125583) | 3.9338 ± 0.297475 (W 0.0204578) | 🔵 colmat 1.30× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1` | 7.69302 ± 0.402192 (W 0.0251118) | 16.1262 ± 0.0344559 (W 0.59755) | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 8.05303 ± 0.381172 (W 0.0210082) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/2048x128/b1` | 5.07354 ± 0.107979 (W 0.0262209) | 8.10948 ± 0.783101 (W 0.108156) | 🔵 colmat 1.60× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/2048x128/b1 [api-inclusive]` | 5.18258 ± 0.0500653 (W 0.0445327) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `householder_apply/2048x128/b1 [block(basis=128,target=128)]` | 3.99521 ± 0.0448023 (W 0.0280945) | 3.49472 ± 0.432966 (W 0.0557097) | 🔴 colmat 1.14× slower than `lapack-openblas` (marginal: spread 0.95 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/2048x128/b1 [sequence(basis=128,target=128)]` | 4.00438 ± 0.035764 (W 0.00614679) | 9.25396 ± 2.49369 (W 0.697411) | 🔵 colmat 2.31× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/2048x128/b1` | 2.26535 ± 0.205092 (W 0.0131323) | 3.26389 ± 0.19118 (W 0.0285957) | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/2048x128/b1 [api-inclusive]` | 2.68135 ± 0.0252614 (W 0.0122093) | - | - | `*` one row has no measurement here |
| `qr/2048x128/b1` | 7.10302 ± 0.298156 (W 0.0798796) | 13.1639 ± 1.30359 (W 0.368672) | 🔵 colmat 1.85× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/2048x128/b1 [api-inclusive]` | 9.41484 ± 0.201768 (W 0.0126216) | - | - | `*` one row has no measurement here |
| `qr_factor/2048x128/b1` | 4.79813 ± 0.0904213 (W 0.0118143) | 4.3114 ± 0.0276019 (W 0.126145) | 🔴 colmat 1.11× slower than `lapack-openblas` |  |
| `svd_thin/2048x128/b1` | 11.3319 ± 0.0493794 (W 0.0183237) | 22.2487 ± 5.83196 (W 0.281281) | 🔵 colmat 1.96× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/2048x128/b1 [api-inclusive]` | 11.8288 ± 0.0156193 (W 0.10389) | - | - | `*` one row has no measurement here |
| `svd_values/2048x128/b1` | 7.16277 ± 0.210557 (W 0.100538) | 14.0578 ± 0.0207564 (W 0.86391) | 🔵 colmat 1.96× faster than `lapack-openblas` |  |
| `svd_values/2048x128/b1 [api-inclusive]` | 7.21268 ± 0.16766 (W 0.0218109) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 1.59115 ± 0.0801711 (W 0.0193402) | 1.85012 ± 0.017573 (W 0.00704323) | 🔵 colmat 1.16× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.5904 ± 0.036247 (W 0.0243772) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 3.36666 ± 0.066608 (W 0.0267171) | 8.69026 ± 0.0336166 (W 0.0272105) | 🔵 colmat 2.58× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 3.32273 ± 0.00168009 (W 0.00460959) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 3.12429 ± 0.00313955 (W 0.00579209) | 8.46743 ± 0.0883544 (W 0.0797996) | 🔵 colmat 2.71× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 9.31167 ± 0.00363948 (W 0.0764588) | 26.8205 ± 0.00385727 (W 0.0738637) | 🔵 colmat 2.88× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 9.34448 ± 0.0418918 (W 0.0745878) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.40665 ± 0.0329908 (W 0.0212827) | 12.7371 ± 0.0486143 (W 0.0334746) | 🔵 colmat 2.89× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.43807 ± 0.0121502 (W 0.0560149) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.318557 ± 0.00785666 (W 0.0035138) | 1.57711 ± 0.023966 (W 21.5241) | `?` not evidence vs `lapack-openblas`: a row's `W` is as large as the difference (rerun) |  |
| `lu/128x2048/b1 [api-inclusive]` | 0.537439 ± 0.000120915 (W 0.0102119) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.64633 ± 0.00728249 (W 0.0198497) | 2.34989 ± 0.0537069 (W 0.0358427) | 🔵 colmat 3.64× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 0.94897 ± 0.00701379 (W 0.0175017) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.586898 ± 0.000241123 (W 0.0217744) | 1.95712 ± 0.0138932 (W 0.0348278) | 🔵 colmat 3.33× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 6.09169 ± 0.00918249 (W 0.078046) | 36.4431 ± 0.838998 (W 0.239685) | 🔵 colmat 5.98× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.1478 ± 0.054508 (W 0.0811632) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.1362 ± 0.276873 (W 0.0561512) | 19.3039 ± 0.576033 (W 0.30534) | 🔵 colmat 4.67× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.36713 ± 0.51897 (W 0.0463678) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.354274 ± 0.00163695 (W 0.00386753) | 5.55072 ± 5.71629 (W 21.3598) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.605443 ± 0.00162917 (W 0.00673297) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.650668 ± 0.000750947 (W 0.00501172) | 2.71311 ± 0.0267357 (W 0.0220144) | 🔵 colmat 4.17× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.02647 ± 0.00679388 (W 0.00993868) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.602773 ± 0.000389616 (W 0.0145358) | 2.28309 ± 0.00332977 (W 0.0150149) | 🔵 colmat 3.79× faster than `lapack-openblas` |  |
| `svd_thin/128x2048/b1` | 6.52954 ± 0.252719 (W 0.0266889) | 48.6669 ± 0.333194 (W 0.35762) | 🔵 colmat 7.45× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 6.85126 ± 0.213196 (W 0.0254476) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.41844 ± 0.00907006 (W 0.0302791) | 27.0169 ± 2.43406 (W 0.533768) | 🔵 colmat 6.11× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 4.49997 ± 0.0973919 (W 0.0598499) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.48751 ± 0.00549776 (W 0.00430319) | 23.4247 ± 29.2068 (W 19.7319) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 0.850661 ± 0.00904743 (W 0.00365972) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 0.730544 ± 0.00364867 (W 0.00409116) | 4.27344 ± 0.0154312 (W 0.0230167) | 🔵 colmat 5.85× faster than `lapack-openblas` |  |
| `qr/128x2048/b1 [api-inclusive]` | 1.27836 ± 0.00522764 (W 0.013211) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 0.637979 ± 0.00323855 (W 0.00531644) | 3.69953 ± 0.240798 (W 0.0138591) | 🔵 colmat 5.80× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 7.67778 ± 0.425736 (W 0.0233329) | 75.134 ± 15.0712 (W 4.04024) | 🔵 colmat 9.79× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 8.02288 ± 0.1928 (W 0.0238558) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 4.96387 ± 0.0136465 (W 0.0199712) | 33.5332 ± 0.243428 (W 0.670985) | 🔵 colmat 6.76× faster than `lapack-openblas` |  |
| `svd_values/128x2048/b1 [api-inclusive]` | 5.06783 ± 0.0876388 (W 0.0285732) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `lu/128x2048/b1` | 0.800801 ± 0.0278848 (W 0.00442704) | 5.70317 ± 0.222254 (W 0.0419577) | 🔵 colmat 7.12× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/128x2048/b1 [api-inclusive]` | 1.42986 ± 0.0448235 (W 0.0050563) | - | - | `*` one row has no measurement here |
| `qr/128x2048/b1` | 1.12989 ± 0.0291462 (W 0.049077) | 13.7587 ± 6.8993 (W 0.432638) | 🔵 colmat 12.18× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/128x2048/b1 [api-inclusive]` | 1.68384 ± 0.00826749 (W 0.00754338) | - | - | `*` one row has no measurement here |
| `qr_factor/128x2048/b1` | 1.05743 ± 0.028041 (W 0.0466577) | 10.5147 ± 3.91938 (W 1.40693) | 🔵 colmat 9.94× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1` | 11.7695 ± 0.0277737 (W 0.0233269) | 123.473 ± 38.8873 (W 3.91533) | 🔵 colmat 10.49× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/128x2048/b1 [api-inclusive]` | 12.1328 ± 0.333107 (W 0.0185985) | - | - | `*` one row has no measurement here |
| `svd_values/128x2048/b1` | 7.12229 ± 0.0523096 (W 0.0437726) | 60.0643 ± 22.1816 (W 0.859924) | 🔵 colmat 8.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/128x2048/b1 [api-inclusive]` | 7.14347 ± 0.178009 (W 0.0177758) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 1T (CPU 0, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 10.9487 ± 0.152212 (W 0.0324673) | 11.4405 ± 0.0488512 (W 0.089522) | · |  |
| `cholesky/n1023/b1 [api-inclusive]` | 15.6177 ± 0.875953 (W 0.0420956) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 11.7861 ± 0.0214282 (W 0.105221) | 11.1284 ± 0.136704 (W 0.168704) | 🔴 colmat 1.06× slower than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 10.6062 ± 0.0667544 (W 0.0644689) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 249.869 ± 1.44899 (W 0.557134) | 205.182 ± 0.750923 (W 0.717594) | 🔴 colmat 1.22× slower than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 255.626 ± 4.30051 (W 1.82246) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 249.927 ± 0.325506 (W 0.836642) | 206.887 ± 0.0908321 (W 0.725853) | 🔴 colmat 1.21× slower than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 254.768 ± 1.42265 (W 1.64835) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 105.811 ± 0.712505 (W 0.0450954) | 438.654 ± 8.55046 (W 0.276515) | 🔵 colmat 4.15× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 101.442 ± 0.146747 (W 0.471993) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 107.762 ± 0.243808 (W 0.128458) | 459.199 ± 3.57857 (W 0.466514) | 🔵 colmat 4.26× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 104.07 ± 0.134335 (W 0.706659) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 19.8445 ± 0.0222838 (W 0.0883323) | 21.9457 ± 0.17039 (W 0.116053) | 🔵 colmat 1.11× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 26.0849 ± 0.139754 (W 0.196142) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 20.8377 ± 0.0599033 (W 0.196902) | 21.5003 ± 0.0202636 (W 0.0682537) | · |  |
| `lu/n1025/b1 [api-inclusive]` | 26.2057 ± 0.190882 (W 0.192852) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 92.6843 ± 0.0034528 (W 0.364204) | 127.145 ± 0.136141 (W 0.415708) | 🔵 colmat 1.37× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 100.457 ± 0.556586 (W 0.239769) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 98.7763 ± 0.624028 (W 0.150442) | 126.728 ± 0.137552 (W 0.170463) | 🔵 colmat 1.28× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 105.788 ± 1.49398 (W 0.165127) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 37.9479 ± 0.00947452 (W 0.0887832) | 49.6862 ± 0.0327037 (W 0.0643054) | 🔵 colmat 1.31× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 40.1817 ± 0.120066 (W 0.11309) | 50.0595 ± 0.0601585 (W 0.169441) | 🔵 colmat 1.25× faster than `lapack-openblas` |  |
| `solve/n1023/b1` | 19.5067 ± 0.146638 (W 0.0491227) | 20.9 ± 0.11925 (W 0.0734277) | 🔵 colmat 1.07× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 26.6978 ± 0.419865 (W 0.15609) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 20.3736 ± 0.0853428 (W 0.0527604) | 21.0061 ± 0.072832 (W 0.138948) | · |  |
| `solve/n1025/b1 [api-inclusive]` | 25.7267 ± 0.146002 (W 0.256431) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 440.281 ± 2.69818 (W 0.822986) | 447.351 ± 2.76622 (W 1.00006) | · |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 454.446 ± 3.57532 (W 0.605973) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 436.816 ± 2.26644 (W 0.556117) | 450.208 ± 0.0513487 (W 1.43636) | · |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 449.576 ± 3.29818 (W 1.05045) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 189.578 ± 0.148524 (W 0.213883) | 175.054 ± 0.327022 (W 0.576527) | 🔴 colmat 1.08× slower than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 191.018 ± 1.04497 (W 1.54157) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 180.678 ± 0.950325 (W 0.370269) | 180.026 ± 0.351989 (W 0.629262) | · |  |
| `svd_values/n1025/b1 [api-inclusive]` | 181.941 ± 1.60379 (W 1.35943) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.110719 ± 0.00063781 (W 0.00210687) | 0.292192 ± 0.00273509 (W 0.00347327) | 🔵 colmat 2.64× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.111811 ± 0.00127562 (W 0.00207964) | 0.293659 ± 0.000828729 (W 0.00212338) | 🔵 colmat 2.63× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 16T (CPU 0-15, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 2.9752 ± 0.087648 (W 0.09501) | 3.77158 ± 0.0450505 (W 0.084405) | 🔵 colmat 1.27× faster than `lapack-openblas` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 5.05278 ± 0.0371634 (W 0.0675845) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 2.94404 ± 0.0386179 (W 0.104652) | 3.83119 ± 0.0364506 (W 0.0563764) | 🔵 colmat 1.30× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 4.38755 ± 0.030663 (W 0.0626288) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 59.5904 ± 1.06264 (W 0.341816) | 120.015 ± 1.36049 (W 0.473509) | 🔵 colmat 2.01× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 65.2007 ± 0.346861 (W 1.44022) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 59.3001 ± 0.471572 (W 0.555396) | 121.157 ± 1.99796 (W 0.26711) | 🔵 colmat 2.04× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 62.5752 ± 0.798862 (W 2.38557) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 19.8085 ± 0.109105 (W 0.0846507) | 1760.83 ± 4.67187 (W 1.73535) | 🔵 colmat 88.89× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 24.8902 ± 0.152193 (W 0.214192) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 17.1475 ± 0.182245 (W 0.0701422) | 1780.59 ± 4.44449 (W 0.523664) | 🔵 colmat 103.84× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 21.9252 ± 0.290545 (W 0.16466) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 6.66947 ± 0.790387 (W 0.107497) | 9.47558 ± 0.284402 (W 0.269795) | 🔵 colmat 1.42× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 14.5252 ± 0.741829 (W 0.14992) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1025/b1` | 7.45879 ± 0.129558 (W 0.160426) | 10.7358 ± 1.0985 (W 0.487605) | 🔵 colmat 1.44× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.4087 ± 0.188463 (W 0.498514) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 16.2997 ± 0.331315 (W 0.786317) | 63.8533 ± 1.2909 (W 1.35498) | 🔵 colmat 3.92× faster than `lapack-openblas` |  |
| `qr/n1023/b1 [api-inclusive]` | 24.2341 ± 0.912005 (W 0.197806) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `qr/n1025/b1` | 17.4742 ± 0.086598 (W 1.00855) | 64.9218 ± 0.0246398 (W 0.325862) | 🔵 colmat 3.72× faster than `lapack-openblas` |  |
| `qr/n1025/b1 [api-inclusive]` | 24.4745 ± 0.337076 (W 0.192868) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 9.2182 ± 0.533541 (W 0.266917) | 26.8409 ± 0.143548 (W 0.299364) | 🔵 colmat 2.91× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr_factor/n1025/b1` | 9.63374 ± 0.80378 (W 0.233594) | 26.3411 ± 0.523146 (W 0.201601) | 🔵 colmat 2.73× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 6.53928 ± 0.00757523 (W 0.144504) | 8.99265 ± 0.106292 (W 0.11532) | 🔵 colmat 1.38× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 14.441 ± 0.313631 (W 0.180132) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 6.56691 ± 0.141333 (W 0.160407) | 9.3059 ± 0.171823 (W 0.0949295) | 🔵 colmat 1.42× faster than `lapack-openblas` |  |
| `solve/n1025/b1 [api-inclusive]` | 14.3253 ± 0.543769 (W 0.297443) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_thin/n1023/b1` | 142.303 ± 1.63064 (W 0.850262) | 274.938 ± 1.24353 (W 1.24705) | 🔵 colmat 1.93× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 154.476 ± 1.18643 (W 1.57389) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 143.719 ± 0.566349 (W 0.774959) | 275.795 ± 4.42004 (W 1.19529) | 🔵 colmat 1.92× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 157.461 ± 3.29037 (W 0.541583) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 75.9898 ± 0.384783 (W 0.506168) | 110.53 ± 0.570784 (W 0.192046) | 🔵 colmat 1.45× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 76.8837 ± 1.67565 (W 1.79108) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 74.4246 ± 0.746771 (W 0.279463) | 111.631 ± 1.54204 (W 0.393369) | 🔵 colmat 1.50× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 82.2217 ± 4.71961 (W 5.38363) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.104477 ± 0.00172958 (W 0.00199709) | 0.2887 ± 0.00231648 (W 0.00357553) | 🔵 colmat 2.76× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.097965 ± 5.65685e-05 (W 0.00359173) | 0.299055 ± 0.00355604 (W 0.00452006) | 🔵 colmat 3.05× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 32T (CPU 0-31, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 3.69025 ± 0.279797 (W 0.163727) | 4.64291 ± 0.490587 (W 0.0449178) | 🔵 colmat 1.26× faster than `lapack-openblas` (marginal: spread 0.81 of the difference) | `!` between-start range over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 5.83397 ± 0.870623 (W 0.469809) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `cholesky/n1025/b1` | 3.48359 ± 0.0957366 (W 0.0643999) | 4.78904 ± 0.542459 (W 0.0334943) | 🔵 colmat 1.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 5.03561 ± 0.116224 (W 0.0426856) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 64.0303 ± 0.31073 (W 1.332) | 132.583 ± 1.52013 (W 0.638437) | 🔵 colmat 2.07× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 67.0903 ± 1.31975 (W 2.65511) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 65.5269 ± 1.08046 (W 1.53835) | 134.262 ± 0.542362 (W 0.463732) | 🔵 colmat 2.05× faster than `lapack-openblas` |  |
| `eigh/n1025/b1 [api-inclusive]` | 65.9417 ± 1.31857 (W 3.01772) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 22.294 ± 0.573379 (W 0.0543564) | 2043.96 ± 1.94549 (W 0.604653) | 🔵 colmat 91.68× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 26.554 ± 0.606845 (W 0.0938527) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 18.7239 ± 0.0755918 (W 0.087613) | 2072.98 ± 3.34972 (W 0.964329) | 🔵 colmat 110.71× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 24.4633 ± 0.0386575 (W 0.148142) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 8.73008 ± 0.244478 (W 0.140744) | 12.7521 ± 0.356091 (W 0.378274) | 🔵 colmat 1.46× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 14.5945 ± 0.414988 (W 0.266976) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 8.76242 ± 0.43053 (W 0.224871) | 13.8057 ± 0.690277 (W 0.299556) | 🔵 colmat 1.58× faster than `lapack-openblas` | `!` between-start range over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.5511 ± 0.341579 (W 0.120762) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 16.8448 ± 0.972591 (W 0.958318) | 84.1883 ± 5.10245 (W 7.55136) | 🔵 colmat 5.00× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 25.2387 ± 0.168199 (W 0.240238) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 16.9601 ± 0.666367 (W 0.591502) | 84.7093 ± 10.1485 (W 6.37105) | 🔵 colmat 4.99× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 24.6708 ± 0.188205 (W 0.167067) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 11.1015 ± 0.3642 (W 0.503679) | 34.2405 ± 5.03671 (W 1.42018) | 🔵 colmat 3.08× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 11.4115 ± 1.6099 (W 0.543074) | 30.8357 ± 0.615358 (W 1.43966) | 🔵 colmat 2.70× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 7.31612 ± 0.0599959 (W 0.059207) | 12.3422 ± 0.135774 (W 0.371871) | 🔵 colmat 1.69× faster than `lapack-openblas` |  |
| `solve/n1023/b1 [api-inclusive]` | 15.0984 ± 0.4076 (W 0.206493) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 7.42623 ± 0.105971 (W 0.140395) | 12.3108 ± 0.00137532 (W 0.297689) | 🔵 colmat 1.66× faster than `lapack-openblas` |  |
| `solve/n1025/b1 [api-inclusive]` | 14.6267 ± 0.0367865 (W 0.0856916) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 171.279 ± 1.17721 (W 2.2943) | 286.456 ± 0.396799 (W 1.57329) | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 170.687 ± 1.75189 (W 1.614) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 172.875 ± 4.83198 (W 1.88537) | 288.696 ± 4.58944 (W 2.48102) | 🔵 colmat 1.67× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 170.926 ± 2.58998 (W 1.19702) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 94.7233 ± 0.626316 (W 0.49571) | 114.529 ± 2.87161 (W 1.63864) | 🔵 colmat 1.21× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 97.2986 ± 0.295824 (W 3.44672) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 96.8854 ± 3.02022 (W 0.86822) | 119.126 ± 0.660314 (W 0.177674) | 🔵 colmat 1.23× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 101.223 ± 4.68707 (W 3.59447) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `triangular_solve/n1023/b1` | 0.126679 ± 0.00104935 (W 0.00770795) | 0.287332 ± 0.00592273 (W 0.00582714) | 🔵 colmat 2.27× faster than `lapack-openblas` |  |
| `triangular_solve/n1025/b1` | 0.128563 ± 0.000736805 (W 0.00699585) | 0.296324 ± 0.00982596 (W 0.00432587) | 🔵 colmat 2.30× faster than `lapack-openblas` |  |

## linalg-ohtaka-boundary, f64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 4.80312 ± 0.0476944 (W 0.0307834) | 7.68619 ± 0.00533866 (W 0.065593) | 🔵 colmat 1.60× faster than `lapack-openblas` |  |
| `cholesky/n1023/b1 [api-inclusive]` | 6.7595 ± 0.0556656 (W 0.0181181) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 4.43883 ± 0.0558621 (W 0.0976781) | 6.93384 ± 0.0382446 (W 0.0304608) | 🔵 colmat 1.56× faster than `lapack-openblas` |  |
| `cholesky/n1025/b1 [api-inclusive]` | 5.99785 ± 0.0488597 (W 0.0309376) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 95.4222 ± 2.08064 (W 0.420181) | 203.91 ± 0.107967 (W 4.0212) | 🔵 colmat 2.14× faster than `lapack-openblas` |  |
| `eigh/n1023/b1 [api-inclusive]` | 101.419 ± 5.03385 (W 6.09709) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `eigh/n1025/b1` | 95.996 ± 1.52684 (W 0.287885) | 201.569 ± 9.31334 (W 7.91133) | 🔵 colmat 2.10× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 98.7502 ± 0.199512 (W 6.35033) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 32.6461 ± 1.57871 (W 0.0752841) | 2507.23 ± 31.3833 (W 0.564298) | 🔵 colmat 76.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 37.5732 ± 1.16623 (W 0.113245) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 28.4973 ± 0.793547 (W 0.0407299) | 2526.05 ± 9.86621 (W 1.24052) | 🔵 colmat 88.64× faster than `lapack-openblas` |  |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 31.9903 ± 0.455032 (W 0.0734969) | - | - | `*` one row has no measurement here |
| `lu/n1023/b1` | 10.0021 ± 0.0211008 (W 0.022675) | 33.2381 ± 0.783264 (W 0.475056) | 🔵 colmat 3.32× faster than `lapack-openblas` |  |
| `lu/n1023/b1 [api-inclusive]` | 15.0092 ± 0.0654477 (W 0.148328) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 10.7555 ± 1.02728 (W 0.122017) | 33.9415 ± 1.40172 (W 0.197786) | 🔵 colmat 3.16× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1025/b1 [api-inclusive]` | 14.1926 ± 0.0949446 (W 0.107745) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 19.0862 ± 0.887841 (W 0.738562) | 117.413 ± 1.28582 (W 0.800073) | 🔵 colmat 6.15× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1023/b1 [api-inclusive]` | 27.7666 ± 0.565651 (W 0.193692) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 21.3998 ± 4.3268 (W 0.850835) | 114.912 ± 6.98004 (W 2.11798) | 🔵 colmat 5.37× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1025/b1 [api-inclusive]` | 27.135 ± 0.567433 (W 0.332) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 15.8538 ± 2.84244 (W 0.694416) | 50.6781 ± 1.56288 (W 0.373881) | 🔵 colmat 3.20× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n1025/b1` | 16.5122 ± 1.79482 (W 0.842484) | 50.6251 ± 0.643539 (W 0.421087) | 🔵 colmat 3.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1` | 9.85738 ± 0.397163 (W 0.139286) | 33.8037 ± 1.19864 (W 2.25833) | 🔵 colmat 3.43× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1 [api-inclusive]` | 16.6688 ± 0.435615 (W 0.0785341) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 9.4181 ± 0.316939 (W 0.0688938) | 34.6455 ± 1.30833 (W 2.29612) | 🔵 colmat 3.68× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1025/b1 [api-inclusive]` | 16.6084 ± 0.357083 (W 0.191407) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 210.273 ± 10.7794 (W 2.85885) | 392.246 ± 17.8965 (W 8.47683) | 🔵 colmat 1.87× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1023/b1 [api-inclusive]` | 215.493 ± 0.213419 (W 3.76694) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 218.504 ± 2.30473 (W 2.26499) | 381.755 ± 32.2638 (W 9.03948) | 🔵 colmat 1.75× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n1025/b1 [api-inclusive]` | 222.77 ± 2.5487 (W 2.93088) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 141.085 ± 0.874116 (W 1.99117) | 163.484 ± 2.74495 (W 1.2136) | 🔵 colmat 1.16× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 136.297 ± 0.497018 (W 3.03514) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 139.371 ± 6.5942 (W 2.9105) | 167.368 ± 0.725649 (W 3.16248) | 🔵 colmat 1.20× faster than `lapack-openblas` | `!` between-start range over 5% |
| `svd_values/n1025/b1 [api-inclusive]` | 138.944 ± 3.33923 (W 5.73241) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.159836 ± 0.0124472 (W 0.0106696) | 0.290038 ± 0.00481752 (W 0.00355633) | 🔵 colmat 1.81× faster than `lapack-openblas` | `!` between-start range over 5% |
| `triangular_solve/n1025/b1` | 0.158845 ± 0.0113844 (W 0.00371684) | 0.29939 ± 0.00677974 (W 0.00462645) | 🔵 colmat 1.88× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-openblas (ms) | vs `lapack-openblas` | notes |
|---|---|---|---|---|
| `cholesky/n1023/b1` | 6.84921 ± 0.138533 (W 0.014966) | 13.5309 ± 1.5879 (W 0.450647) | 🔵 colmat 1.98× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1023/b1 [api-inclusive]` | 9.18467 ± 0.0544182 (W 0.0888167) | - | - | `*` one row has no measurement here |
| `cholesky/n1025/b1` | 6.3085 ± 0.0515778 (W 0.0232245) | 12.7512 ± 1.9587 (W 0.145006) | 🔵 colmat 2.02× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n1025/b1 [api-inclusive]` | 8.24952 ± 0.0181048 (W 0.0912063) | - | - | `*` one row has no measurement here |
| `eigh/n1023/b1` | 172.849 ± 3.1253 (W 1.07012) | 340.587 ± 25.6274 (W 6.08677) | 🔵 colmat 1.97× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1023/b1 [api-inclusive]` | 186.394 ± 0.20539 (W 3.57718) | - | - | `*` one row has no measurement here |
| `eigh/n1025/b1` | 176.622 ± 0.794888 (W 2.0275) | 318.177 ± 13.0226 (W 13.0175) | 🔵 colmat 1.80× faster than `lapack-openblas` | `!` between-start range over 5% |
| `eigh/n1025/b1 [api-inclusive]` | 189.803 ± 2.13701 (W 3.56852) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1023/b1` | 61.7661 ± 0.129772 (W 0.598388) | 3634.21 ± 73.8285 (W 16.3732) | 🔵 colmat 58.84× faster than `lapack-openblas` |  |
| `full_piv_lu/n1023/b1 [api-inclusive]` | 59.7688 ± 1.64255 (W 0.501619) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n1025/b1` | 51.7363 ± 0.866356 (W 0.555164) | 2349.69 ± 1931.83 (W 442.873) | 🔵 colmat 45.42× faster than `lapack-openblas` (marginal: spread 0.84 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n1025/b1 [api-inclusive]` | 53.1484 ± 1.90292 (W 0.838988) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n1023/b1` | 18.9783 ± 0.600744 (W 0.0954945) | 99.0973 ± 5.9442 (W 0.596853) | 🔵 colmat 5.22× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n1023/b1 [api-inclusive]` | 20.5623 ± 0.0921381 (W 0.290569) | - | - | `*` one row has no measurement here |
| `lu/n1025/b1` | 19.2125 ± 0.608303 (W 0.346937) | 99.3118 ± 0.104733 (W 0.603497) | 🔵 colmat 5.17× faster than `lapack-openblas` |  |
| `lu/n1025/b1 [api-inclusive]` | 21.6273 ± 0.0986895 (W 0.47687) | - | - | `*` one row has no measurement here |
| `qr/n1023/b1` | 25.1843 ± 2.85069 (W 0.774031) | 208.418 ± 6.57751 (W 22.0506) | 🔵 colmat 8.28× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n1023/b1 [api-inclusive]` | 32.9185 ± 0.308926 (W 1.68001) | - | - | `*` one row has no measurement here |
| `qr/n1025/b1` | 24.2747 ± 2.09809 (W 0.90038) | 235.328 ± 28.274 (W 33.2733) | 🔵 colmat 9.69× faster than `lapack-openblas` | `!` between-start range over 5% |
| `qr/n1025/b1 [api-inclusive]` | 29.0747 ± 0.279228 (W 1.04254) | - | - | `*` one row has no measurement here |
| `qr_factor/n1023/b1` | 24.4803 ± 0.381882 (W 0.766135) | 91.6116 ± 2.10212 (W 1.59829) | 🔵 colmat 3.74× faster than `lapack-openblas` |  |
| `qr_factor/n1025/b1` | 25.3854 ± 1.43512 (W 1.29892) | 89.4438 ± 0.864074 (W 0.488668) | 🔵 colmat 3.52× faster than `lapack-openblas` | `!` between-start range over 5% |
| `solve/n1023/b1` | 16.9436 ± 0.576042 (W 0.346309) | 107.254 ± 14.4979 (W 6.22774) | 🔵 colmat 6.33× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1023/b1 [api-inclusive]` | 22.4274 ± 0.114531 (W 0.68759) | - | - | `*` one row has no measurement here |
| `solve/n1025/b1` | 17.7993 ± 0.0652136 (W 0.298611) | 125.814 ± 9.39147 (W 15.335) | 🔵 colmat 7.07× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n1025/b1 [api-inclusive]` | 21.51 ± 0.25879 (W 0.191604) | - | - | `*` one row has no measurement here |
| `svd_thin/n1023/b1` | 300.752 ± 0.118507 (W 3.66345) | 665.919 ± 9.79124 (W 11.8777) | 🔵 colmat 2.21× faster than `lapack-openblas` |  |
| `svd_thin/n1023/b1 [api-inclusive]` | 318.117 ± 0.332315 (W 4.81457) | - | - | `*` one row has no measurement here |
| `svd_thin/n1025/b1` | 311.808 ± 1.20885 (W 3.84559) | 668.817 ± 2.313 (W 9.34743) | 🔵 colmat 2.14× faster than `lapack-openblas` |  |
| `svd_thin/n1025/b1 [api-inclusive]` | 326.939 ± 4.38469 (W 6.68795) | - | - | `*` one row has no measurement here |
| `svd_values/n1023/b1` | 206.442 ± 5.59827 (W 2.07185) | 319.746 ± 2.27221 (W 3.5008) | 🔵 colmat 1.55× faster than `lapack-openblas` |  |
| `svd_values/n1023/b1 [api-inclusive]` | 198.891 ± 1.45481 (W 12.5072) | - | - | `*` one row has no measurement here |
| `svd_values/n1025/b1` | 204.192 ± 3.06136 (W 5.06339) | 321.407 ± 2.53335 (W 8.36187) | 🔵 colmat 1.57× faster than `lapack-openblas` |  |
| `svd_values/n1025/b1 [api-inclusive]` | 198.893 ± 5.55642 (W 6.86151) | - | - | `*` one row has no measurement here |
| `triangular_solve/n1023/b1` | 0.197934 ± 0.010485 (W 0.0112694) | 0.296915 ± 0.0112289 (W 0.0025169) | 🔵 colmat 1.50× faster than `lapack-openblas` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n1025/b1` | 0.199717 ± 0.0111794 (W 0.00747579) | 0.291845 ± 0.000573464 (W 0.0052159) | 🔵 colmat 1.46× faster than `lapack-openblas` | `!` between-start range over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

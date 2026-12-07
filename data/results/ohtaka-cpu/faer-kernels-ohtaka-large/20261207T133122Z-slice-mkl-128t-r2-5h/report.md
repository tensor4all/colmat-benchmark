# `faer-kernels-ohtaka-large` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `bafac4c6c257e8f049c220f3a04be3439e6bc10c`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `a466f5747c379591047a84f79172e625ea6f958e9f424cc86ee462add0b8c14e`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-07T17:15:38.568097Z`
- timing policy: v2, median of 2 reps, priming 250 ms (time-based, identical on every row)
- timing baseline: **not comparable with this campaign's v2 pages** (2 reps < 5; the frozen v2 settings are priming 250 ms and 5 reps, docs/protocol-v2-baseline.md). Too little priming reads a few percent fast, so compare these cells only with runs recorded the same way; a verdict here also needs a ratio beyond 1.10×
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-large --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label slice-mkl-128t-r2-5h --reps 5 --aa 2 --prime-ms 250 --threads 128 --reps 2 --aa 2`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS=*|*|*=1500`, `FBENCH_CELL_OMIT=full_piv_lu|8192|*|lapack-*=vendor full_piv_lu (?getc2, unblocked) at 8192 is not run: extrapolated, not measured, from a 2048 cell on 16T that exceeded 3600 s (#189) with cost scaling as n^3, so it would not fit a 30-minute allocation, see #190`
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-large/20261207T133122Z-slice-mkl-128t-r2-5h/`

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
  Known blind spot: The upstream faer row is not measured on this profile: the 2-process-set budget (`--aa 2`) needs a 2-row arm, so each run measures only the colmat fork and its one vendor arm (MKL for this suite on ohtaka; the small and c64 suites carry the OpenBLAS arm). The upstream faer revision printed in the page header is the pinned baseline of the campaign, not a measured column.
  Known blind spot: Machine state on ohtaka-cpu (ohtaka-fat is in its own note): the ISSP ohtaka F1cpu compute node exposes no cpufreq interface, so boost and governor are unrecorded; the layout is 2 sockets, 8 NUMA nodes of 16 cores (node k = CPUs 16k..16k+15), SMT off, 16 MiB L3 per 4-core CCX.
  Known blind spot: No OpenBLAS arm here and no SMT: this suite is recorded with the MKL arm (oneapi_mkl/2025.2.0 module, MKL 2025.2 with its Intel OpenMP runtime) on one ISSP ohtaka node with SMT off, so its vendor row is not directly comparable with the OpenBLAS rows of the small and c64 suites; at 128T every CPU is measured and no observer CPU exists (the run is recorded with an observer-unavailable caveat that covers the whole run, although the recorder was pinned to CPUs 64-127 for the rows up to 64T).
  Known blind spot: Recorded in slices: the grid is covered by 18 partial runs under `data/results/ohtaka-cpu/faer-kernels-ohtaka-large/` (4096 at each thread budget; 8192 per thread budget and per family), each a 30-minute `i8cpu` allocation on its own node of the same type. The published page is one of those runs (the publisher keeps one run per page and marks it partial); the other slices are in the raw data, not on the page. Cells from different slices were timed on different nodes and in different sessions.
  Known blind spot: This arm is not claimed whole (#189, #190). Two 12-24 h attempts (jobs 3230299 and 3240076) ended without covering the declared grid: one by the idle guard, one at the wall with the 64T and 128T rows never run. So the arm is recorded one thread budget per run (`--threads`), never as one allocation, and a page covers only the thread budget, shapes and families its own command names. Every cell has a per-cell cap of 1500 s declared in `benchmarks/cell_policy.yaml`, deliberately below the 1800 s of one 30-minute slice: a cap above the allocation could never fire, because the allocation would remove the cell with no row at all. A cell cut at its cap leaves one `timeout` row per cut variant, never two rows for one variant; a cell the allocation ends first leaves no row, and that is a gap too. The verification census applies the same cap, but it has no child to kill, so a cell past its cap ends the census with an error naming it and no row. One cell is declared omitted, for the vendor row only: `full_piv_lu` at 8192 (its vendor route `?getc2` is unblocked and level-2; a 2048 cell on 16T exceeded 3600 s, so the cost at 8192 is extrapolated, not measured, to more than 64 h). colmat's own `full_piv_lu` at 8192 is blocked LU and is not omitted. The omission list is evidence-backed only for what it names and is not a claim that nothing else is omitted: `eigh`, `svd_thin` and `svd_values` at 8192 can exceed a 30-minute allocation too (the 8192 note) and are capped, not omitted. Whether the report shows a policy skip as such has not been observed, because no run has been recorded under this declaration. A missing or `timeout` row is a gap in the arm, not a measured zero.
  Known blind spot: Coverage is the declared grid only (see `runs`): the twelve families the landing page compares (gemm, lu, cholesky, solve, qr_factor, qr, eigh, svd_thin, svd_values, full_piv_lu, triangular_solve, householder_apply) at the sizes and thread budgets of the ohtaka-cpu profile, f64 and F order only. `eig` (the non-symmetric eigensolver) and `upgrade_factor` are not declared: the harness implements neither for any row. Runs recorded before this declaration widened (colmat-benchmark#129) measured gemm, lu, cholesky and qr_factor only; their pages stay what they measured and are not a coverage claim for the other families.
  Known blind spot: `full_piv_lu` is declared on square shapes only, because its vendor route is LAPACK `?getc2`, which is square only (#133); the faer rows would take a rectangular shape, but a rectangular cell would have no vendor opponent. `?getc2` is also the unblocked, level-2 routine against colmat's blocked `full_piv_lu`, with no vendor-blocked alternative, so the vendor row does not scale with the thread budget the way the faer row does: that row measures the route, not a like-for-like algorithm (`fbench info` prints it as `route_difference.full_piv_lu`).
  Known blind spot: Rectangular shapes (the tall and wide populations) carry only the families defined on them: `lu`, `qr_factor`, `qr`, `svd_values`, `svd_thin`, and `householder_apply` on the tall shape. `cholesky`, `solve`, `triangular_solve`, `eigh` and `full_piv_lu` are square-only here and appear in the square populations alone; `householder_apply` is not declared on the wide shape, as in the zen5 suites. The `cholesky`/`eigh`/`solve`/`triangular_solve` sentence above describes the harness's gate; on this profile the declaration never reaches it.
  Known blind spot: `householder_apply`, `triangular_solve` and `full_piv_lu` vendor routes (`?larfb`/`?ormqr`, `?trsm`, `?getc2`) take the operands the faer rows built: reflectors, `T` (`?larft`) and the triangular factor are prepared outside timing, so the vendor row times the apply or solve alone, as the faer rows do (`docs/reliable-measurement.md`).
  Known blind spot: Fixture and check cost at 8192 is outside timing but inside the allocation: `eigh`, `svd_thin` and `svd_values` build their input and, after the last timed call, check the result with an O(n^3) reconstruction at the cell's own size, and the vendor `full_piv_lu` route `?getc2` is unblocked (level-2), so its per-call time at 8192 is far above the blocked routes'. None of this is in a timed sample, but at 8192 one such family can exceed a 30-minute `i8cpu` allocation by itself, so the 8192 grid of the wider family set is recorded in more and smaller slices (one family per slice where needed) than the four-family grid was; a slice that does not fit is a partial run, not a measured zero.
  Known blind spot: The boundary population is 4095 and 4097, the zen5 suites' 255/257 and 511/513 block-boundary diagnostic moved up to this suite's 4096 tier. The 8191/8193 pair is not declared: at 8192 the cost of the full family set is already the binding limit of a debug-queue slice.
  Known blind spot: Residual-check coverage narrowed: the verification census (`verify`) covers the 4096-class cells only (4096, 4095/4097, 8192x512, 512x8192), at every thread budget; no 8192 square is in it. A timed process also checks the result of its last timed call at the cell's own size (the harness's `timing::measure` ends in the cell's check), so a wrong 8192 result fails its row; that check is not part of the census and records no residual. Where this page says every timed cell matches a verification census, read it with this limit.
- **Rows** — one row per engine in every table below:
  - `colmat` — (undocumented in the suite declaration)
  - `lapack-mkl` — The same calls against Intel oneAPI MKL, linked from the installation `MKLROOT` names. One binary links one vendor library, so this row is measured by its own build of the harness and recorded as its own run; no page carries two vendor arms. The LP64 interface layer and the threading layer are pinned by the harness before the first MKL call, because MKL otherwise lets the environment choose them and the interface layer is an ABI.
    Identity: the MKL build recorded in this run's manifest (`providers[mkl]`)
    Caveat: MKL reports no dispatched-kernel name and no processor count, so its manifest records neither rather than inferring them. Its threading is vendor-owned, as for OpenBLAS.
    As measured: linked shared; mkl 2025.2; kernel not reported by the vendor

## Hardware

- CPU: `AMD EPYC 7702`
- logical CPUs: `128`
- L3: `16384K`
- L3 domains: `16 MiB shared per 4-core CCX, 32 CCXs (CPUs 4k-4k+3)`
- OS / arch: `Linux 4.18.0-372.9.1.el8.x86_64` / `x86_64`
- hostname: `c18u04n4`
- CPU sets: 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 15 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.

Every verified cell matches a successful verification census, including operation variants.
Verification was narrowed (`verification.grid`): only the shapes n = 4096, 4096x4096x4096, 4095, 4097, 8192x512, 512x8192 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 2 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 4.03%, worst 143.09% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 70 of 155 engine cells exceed 5% and carry `!`; median within-process relative SD 1.52%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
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
two rows (combined between-start SD, floored at 5%), larger than the sum of the two rows' `±`,
larger than each compared row's `W` and between-start range (max - min of the per-start
medians in the run CSVs, the magnitude behind `!` and `p`), always with the measured
library as the subject:
`🔵 <row> X faster than <row>` / `🔴 <row> X slower than <row>` (the subject is the first column of the table, the compared row is named in
the cell, not only in the column header), `·` inside the band, within the rows' `±` or
either compared row's between-start range, `?` a row's `W` is as large as the difference
(not evidence either way; rerun the cell), `(marginal: …)` a verdict whose largest
spread is at least 60% of its difference, `-` that row is not
measured in this arm. `notes` carries the cell warnings (`*` a declared row has no measurement,
`!` between-start range over 5%, `p` position effect over 5%, dispatch-dominated means the
row is under 20 us so 4T/8T pay thread-region start-up). Per-start ratios and every
chronological sample are in the run directory named at the top of this page (`run*.csv`).
These describe the recorded revisions; they are not a regression claim.
Below the timing baseline (see the header) `·` also means a ratio within 1.10×.

## gemm-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/4096x4096x4096/b1` | 271.942 ± 11.121 (W 5.18974) | 202.865 ± 10.5695 (W 1.61898) | 🔴 colmat 1.34× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 2323.56 ± 285.519 (W 0.455796) | 1823.7 ± 334.069 (W 429.575) | · | `!` between-start range over 5%; `p` position effect over 5% |

## linalg-ohtaka, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n4096/b1` | 212.783 ± 0.560085 (W 1.06908) | 174.637 ± 2.72531 (W 4.73693) | 🔴 colmat 1.22× slower than `lapack-mkl` |  |
| `cholesky/n4096/b1 [api-inclusive]` | 260.856 ± 0.272318 (W 3.28419) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 1517.89 ± 23.6115 (W 3.00159) | 1088.36 ± 548.373 (W 35.8775) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 1691.96 ± 36.3269 (W 28.0916) | - | - | `*` one row has no measurement here |
| `eigh/n4096/b1` | 3478.58 ± 303.117 (W 94.4279) | 5425.11 ± 781.638 (W 221.839) | 🔵 colmat 1.56× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n4096/b1 [api-inclusive]` | 4400.83 ± 93.7516 (W 988.632) | - | - | `*` one row has no measurement here |
| `eigh/n8192/b1` | 24751.6 ± 2049.95 (W 1352) | 100110 ± 2852.3 (W 9102.71) | 🔵 colmat 4.04× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n8192/b1 [api-inclusive]` | 27957.3 ± 7321.14 (W 2729.1) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n4096/b1` | 663.608 ± 137.055 (W 26.1716) | 50821.6 ± 1603.46 (W 186.821) | 🔵 colmat 76.58× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n4096/b1 [api-inclusive]` | 839.073 ± 20.5014 (W 7.24911) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n8192/b1` | 4435.25 ± 235.031 (W 1186.46) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n8192/b1 [api-inclusive]` | 4452.95 ± 110.342 (W 99.5867) | - | - | `*` one row has no measurement here |
| `householder_apply/n4096/b1 [block(basis=4096,target=4096)]` | 551.975 ± 93.7991 (W 20.6972) | 6877.77 ± 566.811 (W 457.155) | 🔵 colmat 12.46× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/n4096/b1 [sequence(basis=4096,target=4096)]` | 721.662 ± 199.356 (W 109.171) | 149.86 ± 35.6256 (W 1.21552) | 🔴 colmat 4.82× slower than `lapack-mkl` | `!` between-start range over 5% |
| `householder_apply/n8192/b1 [block(basis=8192,target=8192)]` | 6275.18 ± 177.545 (W 73.0853) | 44965.5 ± 1368.22 (W 509.884) | 🔵 colmat 7.17× faster than `lapack-mkl` |  |
| `householder_apply/n8192/b1 [sequence(basis=8192,target=8192)]` | 7550.74 ± 201.294 (W 285.7) | 2540.76 ± 171.673 (W 16.7971) | 🔴 colmat 2.97× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1` | 425.317 ± 15.2244 (W 6.79537) | 225.22 ± 10.5479 (W 10.0469) | 🔴 colmat 1.89× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n4096/b1 [api-inclusive]` | 461.488 ± 12.4134 (W 5.68958) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 5651.67 ± 689.6 (W 2977.79) | 1260.47 ± 215.083 (W 271.449) | 🔴 colmat 4.48× slower than `lapack-mkl` (marginal: spread 0.68 of the difference) | `!` between-start range over 5% |
| `lu/n8192/b1 [api-inclusive]` | 6763.65 ± 9.32475 (W 46.4298) | - | - | `*` one row has no measurement here |
| `qr/n4096/b1` | 673.109 ± 18.4796 (W 8.80814) | 707.68 ± 89.7786 (W 41.8415) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n4096/b1 [api-inclusive]` | 711.257 ± 23.1556 (W 15.6831) | - | - | `*` one row has no measurement here |
| `qr/n8192/b1` | 5837.09 ± 729.316 (W 973.222) | 3960.7 ± 270.391 (W 164.054) | 🔴 colmat 1.47× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n8192/b1 [api-inclusive]` | 7200.4 ± 124.146 (W 129.703) | - | - | `*` one row has no measurement here |
| `qr_factor/n4096/b1` | 447.303 ± 2.98064 (W 2.30974) | 382.652 ± 10.5378 (W 9.72081) | 🔴 colmat 1.17× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 4092 ± 75.0653 (W 14.2205) | 2503.9 ± 49.8194 (W 379.035) | 🔴 colmat 1.63× slower than `lapack-mkl` |  |
| `solve/n4096/b1` | 402.82 ± 15.2526 (W 4.83448) | 228.01 ± 4.75606 (W 4.40862) | 🔴 colmat 1.77× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n4096/b1 [api-inclusive]` | 437.754 ± 6.63255 (W 0.657588) | - | - | `*` one row has no measurement here |
| `solve/n8192/b1` | 7052.72 ± 337.172 (W 1270.55) | 1467.6 ± 87.4514 (W 312.615) | 🔴 colmat 4.81× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n8192/b1 [api-inclusive]` | 6787.15 ± 36.2643 (W 26.3911) | - | - | `*` one row has no measurement here |
| `svd_thin/n4096/b1` | 11723.1 ± 2770.36 (W 866.569) | 20580.2 ± 365.462 (W 1824.19) | 🔵 colmat 1.76× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4096/b1 [api-inclusive]` | 13895.7 ± 83.7982 (W 118.672) | - | - | `*` one row has no measurement here |
| `svd_thin/n8192/b1` | 63102.6 ± 4841.1 (W 698.289) | 148618 ± 13809.8 (W 25993.7) | 🔵 colmat 2.36× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n8192/b1 [api-inclusive]` | 66829.8 ± 879.291 (W 221.086) | - | - | `*` one row has no measurement here |
| `svd_values/n4096/b1` | 13169 ± 963.293 (W 441.943) | 7905.8 ± 467.638 (W 1157.3) | 🔴 colmat 1.67× slower than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/n4096/b1 [api-inclusive]` | 11123.1 ± 601.744 (W 143.701) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `svd_values/n8192/b1` | 56731.6 ± 681.933 (W 55.8914) | 64257.9 ± 12315.5 (W 5233.24) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n8192/b1 [api-inclusive]` | 55990.4 ± 1184.15 (W 1381.64) | - | - | `*` one row has no measurement here |
| `triangular_solve/n4096/b1` | 1.82836 ± 0.0259148 (W 0.00712693) | 7.39103 ± 0.0476919 (W 0.0169957) | 🔵 colmat 4.04× faster than `lapack-mkl` |  |
| `triangular_solve/n8192/b1` | 7.12958 ± 0.558201 (W 0.0469126) | 16.9994 ± 1.1773 (W 0.0126703) | 🔵 colmat 2.38× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Not applicable to this population's shapes and reported as skipped: `full_piv_lu/8192`.

## linalg-ohtaka-tall, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `householder_apply/8192x512/b1 [block(basis=512,target=512)]` | 171.854 ± 8.5342 (W 8.14179) | 201.083 ± 36.3739 (W 5.35437) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `householder_apply/8192x512/b1 [sequence(basis=512,target=512)]` | 179.678 ± 4.43009 (W 3.07441) | 56.0577 ± 4.73323 (W 0.835269) | 🔴 colmat 3.21× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/8192x512/b1` | 52.9708 ± 0.0399452 (W 1.17825) | 22.9478 ± 1.23075 (W 0.202968) | 🔴 colmat 2.31× slower than `lapack-mkl` | `!` between-start range over 5% |
| `lu/8192x512/b1 [api-inclusive]` | 60.5366 ± 1.86363 (W 1.13679) | - | - | `*` one row has no measurement here |
| `qr/8192x512/b1` | 202.845 ± 3.45276 (W 1.34117) | 154.865 ± 38.6421 (W 2.49802) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/8192x512/b1 [api-inclusive]` | 206.175 ± 0.727585 (W 3.60777) | - | - | `*` one row has no measurement here |
| `qr_factor/8192x512/b1` | 135.488 ± 4.31961 (W 1.81885) | 74.1503 ± 0.0317311 (W 3.28842) | 🔴 colmat 1.83× slower than `lapack-mkl` |  |
| `svd_thin/8192x512/b1` | 260.875 ± 4.06115 (W 2.18665) | 499.834 ± 33.8808 (W 7.17191) | 🔵 colmat 1.92× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/8192x512/b1 [api-inclusive]` | 281.326 ± 0.5334 (W 10.2646) | - | - | `*` one row has no measurement here |
| `svd_values/8192x512/b1` | 202.132 ± 15.1525 (W 2.26447) | 233.226 ± 0.876554 (W 3.93036) | 🔵 colmat 1.15× faster than `lapack-mkl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/8192x512/b1 [api-inclusive]` | 202.901 ± 13.1836 (W 13.5872) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |

## linalg-ohtaka-wide, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `lu/512x8192/b1` | 29.4498 ± 0.332527 (W 0.28887) | 202.559 ± 204.946 (W 17.9459) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/512x8192/b1 [api-inclusive]` | 41.1755 ± 0.547367 (W 0.148312) | - | - | `*` one row has no measurement here |
| `qr/512x8192/b1` | 15.5218 ± 1.29775 (W 0.105299) | 28.4618 ± 2.45153 (W 0.0788) | 🔵 colmat 1.83× faster than `lapack-mkl` | `!` between-start range over 5% |
| `qr/512x8192/b1 [api-inclusive]` | 28.9795 ± 0.698976 (W 0.310754) | - | - | `*` one row has no measurement here |
| `qr_factor/512x8192/b1` | 15.1524 ± 0.362493 (W 0.165488) | 27.4155 ± 1.42506 (W 0.0887143) | 🔵 colmat 1.81× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_thin/512x8192/b1` | 291.958 ± 1.67738 (W 2.50219) | 3657.16 ± 510.488 (W 44.4496) | 🔵 colmat 12.53× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/512x8192/b1 [api-inclusive]` | 332.627 ± 4.18319 (W 9.82791) | - | - | `*` one row has no measurement here |
| `svd_values/512x8192/b1` | 240.012 ± 9.82607 (W 10.6279) | 928.801 ± 3.27027 (W 0.578023) | 🔵 colmat 3.87× faster than `lapack-mkl` | `!` between-start range over 5% |
| `svd_values/512x8192/b1 [api-inclusive]` | 240.356 ± 2.27309 (W 8.75111) | - | - | `*` one row has no measurement here |

## linalg-ohtaka-boundary, f64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n4095/b1` | 216.174 ± 0.718838 (W 0.554744) | 169.887 ± 0.30497 (W 3.12748) | 🔴 colmat 1.27× slower than `lapack-mkl` |  |
| `cholesky/n4095/b1 [api-inclusive]` | 264.108 ± 1.13098 (W 0.244476) | - | - | `*` one row has no measurement here |
| `cholesky/n4097/b1` | 211.065 ± 0.914 (W 1.15254) | 170.989 ± 2.52342 (W 1.11285) | 🔴 colmat 1.23× slower than `lapack-mkl` |  |
| `cholesky/n4097/b1 [api-inclusive]` | 267.157 ± 0.358877 (W 1.65127) | - | - | `*` one row has no measurement here |
| `eigh/n4095/b1` | 4065.73 ± 567.274 (W 326.382) | 7964.14 ± 843.201 (W 610.555) | 🔵 colmat 1.96× faster than `lapack-mkl` | `!` between-start range over 5% |
| `eigh/n4095/b1 [api-inclusive]` | 4375.59 ± 30.3158 (W 619.124) | - | - | `*` one row has no measurement here |
| `eigh/n4097/b1` | 4282.72 ± 324.99 (W 285.776) | 7750.93 ± 1764.24 (W 617.085) | 🔵 colmat 1.81× faster than `lapack-mkl` (marginal: spread 0.72 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `eigh/n4097/b1 [api-inclusive]` | 5475.06 ± 766.664 (W 478.343) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `full_piv_lu/n4095/b1` | 637.233 ± 208.368 (W 31.641) | 53803.5 ± 483.552 (W 175.902) | 🔵 colmat 84.43× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `full_piv_lu/n4095/b1 [api-inclusive]` | 837.166 ± 17.3408 (W 7.80883) | - | - | `*` one row has no measurement here |
| `full_piv_lu/n4097/b1` | 763.692 ± 4.7775 (W 1.89393) | 55026.1 ± 21.4164 (W 305.827) | 🔵 colmat 72.05× faster than `lapack-mkl` |  |
| `full_piv_lu/n4097/b1 [api-inclusive]` | 874.733 ± 65.7548 (W 14.8562) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n4095/b1` | 355.76 ± 5.67505 (W 8.36577) | 219.281 ± 2.91814 (W 6.88167) | 🔴 colmat 1.62× slower than `lapack-mkl` |  |
| `lu/n4095/b1 [api-inclusive]` | 446.34 ± 6.47203 (W 19.0806) | - | - | `*` one row has no measurement here |
| `lu/n4097/b1` | 357.306 ± 4.13346 (W 1.54821) | 225.936 ± 1.0296 (W 2.76935) | 🔴 colmat 1.58× slower than `lapack-mkl` |  |
| `lu/n4097/b1 [api-inclusive]` | 441.264 ± 1.27214 (W 4.05234) | - | - | `*` one row has no measurement here |
| `qr/n4095/b1` | 736.253 ± 34.1159 (W 14.3668) | 700.756 ± 57.418 (W 87.3122) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `qr/n4095/b1 [api-inclusive]` | 801.179 ± 5.30912 (W 15.1183) | - | - | `*` one row has no measurement here |
| `qr/n4097/b1` | 711.994 ± 3.71158 (W 12.9411) | 571.095 ± 27.7209 (W 5.38331) | 🔴 colmat 1.25× slower than `lapack-mkl` | `!` between-start range over 5% |
| `qr/n4097/b1 [api-inclusive]` | 824.755 ± 2.39269 (W 10.2584) | - | - | `*` one row has no measurement here |
| `qr_factor/n4095/b1` | 472.746 ± 0.348319 (W 5.63528) | 398.736 ± 31.3546 (W 11.2573) | 🔴 colmat 1.19× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n4097/b1` | 474.451 ± 5.26512 (W 1.29872) | 403.437 ± 3.15424 (W 11.5845) | 🔴 colmat 1.18× slower than `lapack-mkl` |  |
| `solve/n4095/b1` | 341.781 ± 14.5068 (W 3.34352) | 218.167 ± 5.40145 (W 5.26611) | 🔴 colmat 1.57× slower than `lapack-mkl` | `!` between-start range over 5% |
| `solve/n4095/b1 [api-inclusive]` | 453.257 ± 2.43004 (W 7.24421) | - | - | `*` one row has no measurement here |
| `solve/n4097/b1` | 355.68 ± 23.8973 (W 4.42286) | 234.331 ± 7.11452 (W 9.06393) | 🔴 colmat 1.52× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `solve/n4097/b1 [api-inclusive]` | 438.608 ± 0.762131 (W 3.74145) | - | - | `*` one row has no measurement here |
| `svd_thin/n4095/b1` | 9267.05 ± 1354.08 (W 2108.75) | 11023.9 ± 3393.57 (W 1474.88) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4095/b1 [api-inclusive]` | 13626.4 ± 463.499 (W 86.9729) | - | - | `*` one row has no measurement here |
| `svd_thin/n4097/b1` | 11133.9 ± 4066.04 (W 2221.75) | 13714.2 ± 2094.85 (W 2555.01) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_thin/n4097/b1 [api-inclusive]` | 13712.3 ± 91.913 (W 182.394) | - | - | `*` one row has no measurement here |
| `svd_values/n4095/b1` | 12711.1 ± 75.9253 (W 108.4) | 7548.01 ± 2425.91 (W 1947.37) | 🔴 colmat 1.68× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n4095/b1 [api-inclusive]` | 11604.7 ± 306.919 (W 234.856) | - | - | `*` one row has no measurement here |
| `svd_values/n4097/b1` | 14338.8 ± 1285.01 (W 811.31) | 5101.46 ± 43.0343 (W 936.504) | 🔴 colmat 2.81× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `svd_values/n4097/b1 [api-inclusive]` | 12100 ± 67.4564 (W 490.775) | - | - | `*` one row has no measurement here |
| `triangular_solve/n4095/b1` | 3.1794 ± 0.0824596 (W 0.0177919) | 6.9664 ± 0.445856 (W 0.0161524) | 🔵 colmat 2.19× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `triangular_solve/n4097/b1` | 1.84637 ± 0.0248626 (W 0.0192588) | 6.95931 ± 0.465226 (W 0.00065867) | 🔵 colmat 3.77× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

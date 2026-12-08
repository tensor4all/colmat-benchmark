# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `859689f8172cafae58196f3896638fcbf8d6f3d8`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `a466f5747c379591047a84f79172e625ea6f958e9f424cc86ee462add0b8c14e`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-08T22:17:53.716761Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor mkl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-c64-mkl --reps 5 --aa 2 --prime-ms 250 --threads 64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261208T204257Z-pin81560-c64-mkl/`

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
  Known blind spot: Known limitation: Coverage is the declared grid only (see `runs`): a subset of families (gemm, LU, Cholesky, QR factor) at the sizes and thread budgets of the ohtaka-cpu profile. SVD, eigen and the other decompositions are not measured on this profile.
  Known blind spot: Residual-check coverage narrowed: the residual check runs at 2048 (every thread budget) only; the 8192 c64 spot cells are timed on the same code paths without a residual check at their own size, because the harness check product is a single-threaded blocked triple loop. Where this page says every timed cell matches a verification census, read it with this limit.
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
- hostname: `c14u01n1`
- CPU sets: 64T -> `0-63`, 128T -> `0-127`
- CPU allocation: read from Cpus_allowed_list of /proc/self/status, read inside the measured process (the harness's <csv>.affinity sidecar); **declared** = the wrapper pinned the process to the profile's list, **allocated** = the scheduler placed it and the list is its answer
  - 64T: **allocated**, process allowed `0-63` (64 CPUs, per NUMA node 16/16/16/16/0/0/0/0, 6 cell(s) reported); matches the declaration
  - 128T: **allocated**, process allowed `0-127` (128 CPUs, per NUMA node 16/16/16/16/16/16/16/16, 6 cell(s) reported); matches the declaration
- CPU placement of this dataset: **(a) allocated** - every row was launched through the site's placement (`srun -c <threads>`); the CPU set printed is the scheduler's answer.

Every verified cell matches a successful verification census, including operation variants.
Verification was narrowed (`verification.grid`): only the shapes n = 2048, 2048x2048x2048 were verified. Cells at the other declared shapes of those populations were timed and had to succeed, but no verification checked them; a population the grid does not name was verified at every shape.
Each cell is median of process medians ± sample SD of those medians; W is the median
within-process sample SD. All values are milliseconds. These are descriptive spreads,
not confidence intervals. The between-process spread includes the rotating-order schedule.
Each process retains 5 chronological calls; 2 complete process sets were declared and recorded.
Spread guide (computed from this run's own rows): per-engine between-start range median 1.94%, worst 89.68% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 10 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 1.43%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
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

## gemm-ohtaka, c64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 80.1381 ± 4.71921 (W 0.468205) | 103.043 ± 4.09968 (W 2.36432) | 🔵 colmat 1.29× faster than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 4493.78 ± 101.025 (W 167.437) | 4144.04 ± 56.2327 (W 250.532) | 🔴 colmat 1.08× slower than `lapack-mkl` (marginal: spread 0.72 of the difference) |  |

## gemm-ohtaka, c64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 91.0856 ± 0.509843 (W 4.42629) | 110.542 ± 70.0997 (W 3.48644) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 4330.47 ± 5.64709 (W 723.675) | 3907.46 ± 210.174 (W 506.801) | `?` not evidence vs `lapack-mkl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5% |

## linalg-ohtaka, c64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 39.4668 ± 0.0115817 (W 2.12248) | 60.7826 ± 0.96386 (W 0.970557) | 🔵 colmat 1.54× faster than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 56.0474 ± 0.965551 (W 0.813347) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2309.6 ± 19.5062 (W 18.0476) | 2708.78 ± 17.2267 (W 28.2256) | 🔵 colmat 1.17× faster than `lapack-mkl` |  |
| `cholesky/n8192/b1 [api-inclusive]` | 2514.52 ± 2.5211 (W 12.3939) | - | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 107.608 ± 2.83466 (W 1.33671) | 97.3186 ± 0.917059 (W 3.10185) | 🔴 colmat 1.11× slower than `lapack-mkl` |  |
| `lu/n2048/b1 [api-inclusive]` | 147.18 ± 11.5443 (W 2.53503) | - | - | `*` one row has no measurement here; `!` between-start range over 5% |
| `lu/n8192/b1` | 7460.99 ± 24.2958 (W 156.273) | 5012.69 ± 0.9304 (W 51.813) | 🔴 colmat 1.49× slower than `lapack-mkl` |  |
| `lu/n8192/b1 [api-inclusive]` | 7277.93 ± 85.9902 (W 136.16) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 108.234 ± 0.0226401 (W 0.399124) | 132.851 ± 1.39116 (W 2.17042) | 🔵 colmat 1.23× faster than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 7611.18 ± 17.3363 (W 42.0396) | 4453.66 ± 69.9461 (W 72.6641) | 🔴 colmat 1.71× slower than `lapack-mkl` |  |

## linalg-ohtaka, c64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-mkl (ms) | vs `lapack-mkl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 72.6034 ± 0.217872 (W 0.36739) | 65.7472 ± 0.707001 (W 1.03144) | 🔴 colmat 1.10× slower than `lapack-mkl` |  |
| `cholesky/n2048/b1 [api-inclusive]` | 96.3272 ± 1.33455 (W 1.50102) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2836.59 ± 253.793 (W 12.5953) | 1809.61 ± 50.1246 (W 221.36) | 🔴 colmat 1.57× slower than `lapack-mkl` | `!` between-start range over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 3268.07 ± 5.82678 (W 87.0526) | - | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 165.712 ± 7.3064 (W 1.58262) | 147.251 ± 4.90714 (W 1.26408) | 🔴 colmat 1.13× slower than `lapack-mkl` (marginal: spread 0.66 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n2048/b1 [api-inclusive]` | 208.348 ± 0.852754 (W 1.13589) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 13284.3 ± 3689.52 (W 2392.19) | 4533.99 ± 161.516 (W 51.2743) | 🔴 colmat 2.93× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n8192/b1 [api-inclusive]` | 19338.2 ± 598.866 (W 394.866) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 185.837 ± 1.76062 (W 4.95567) | 162.001 ± 0.450855 (W 4.56805) | 🔴 colmat 1.15× slower than `lapack-mkl` |  |
| `qr_factor/n8192/b1` | 6356.21 ± 664.639 (W 893.566) | 4769.74 ± 116.371 (W 86.4483) | 🔴 colmat 1.33× slower than `lapack-mkl` | `!` between-start range over 5%; `p` position effect over 5% |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

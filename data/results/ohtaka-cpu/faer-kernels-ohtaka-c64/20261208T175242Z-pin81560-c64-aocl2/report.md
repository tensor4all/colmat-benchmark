# `faer-kernels-ohtaka-c64` on `ohtaka-cpu`

- colmat (fork, measured) commit: `81560db94498478e8dd65153739e208391e434b6`
- colmat version: `0.34.0`
- upstream faer commit: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- upstream faer ref/version: `faer-v0.24.4` / `0.24.4`
- features: `std, rayon`
- colmat / faer rows: `colmat` (the provider in the measured revision; see library and upstream above)
- harness commit: `859689f8172cafae58196f3896638fcbf8d6f3d8`
- toolkit commit: `6f2135c9f706b75732a67ed9801458604cf7f6b3`
- measured binary SHA-256: `4569fbf2ee62ac33f4c65ae948bdfd60574f29e3f398a3ad460aeffdd4dd3716`
- hardware profile: `ohtaka-cpu`
- host role: `measurement` — published dataset host
- observer: **unavailable** (observer unavailable: no CPU lies outside the measured L3 domains): the recorder and the harness driver ran on the measured cores, recorder affinity `64-127`; the observer audit was not run, so compare these cells only with runs recorded the same way
- timestamp: `2026-12-08T20:09:33.584870Z`
- timing policy: v2, median of 5 reps, priming 250 ms (time-based, identical on every row)
- guards: idle window 3 s, max busy 5.0% including SMT siblings, 8 attempts; sampled on the measured cores the recorder shares, so the gate cannot tell the recorder's own load from foreign load
- command: `scripts/record_run.py ohtaka-cpu faer-kernels-ohtaka-c64 --vendor aocl --checkout /home/k0156/k015600/work/cb143-main/extern/colmat --upstream /home/k0156/k015600/work/cb143-main/extern/upstream-faer --label pin81560-c64-aocl2 --reps 5 --aa 2 --prime-ms 250 --threads 64,128`
- harness environment: `FBENCH_ORDER=f`, `FBENCH_PROFILE=ohtaka-cpu`, `FBENCH_CELL_CAPS` unset, `FBENCH_CELL_OMIT` unset
- raw data: `data/results/ohtaka-cpu/faer-kernels-ohtaka-c64/20261208T175242Z-pin81560-c64-aocl2/`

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
  - `lapack-aocl` — The same calls against AMD's AOCL, linked from a tree this profile resolves itself (`scripts/resolve_aocl_root.sh`). One binary links one vendor library, so this row is measured by its own build of the harness and recorded as its own run.
    Identity: the AOCL build recorded in this run's manifest (`providers[aocl]`)
    Caveat: The site's AOCL modules ship BLIS and libflame but not the `utils` component, which the resolver requires, so this row uses AOCL 4.2.0 (GCC build) installed under the account's home with `install.sh -t <prefix> -l blis libflame utils -i lp64` (#207). That is a 4.2.0 tree from 2024, not the version another host's AOCL arm may have used, so these vendor ratios are quotable only against AOCL builds of the same tree.
    As measured: linked shared; aocl 5.1.0; kernel dispatched to `blis=zen2, flame=avx2`; openmp threading; config `AOCL-BLAS 5.1.0 Build 20250430; AOCL-LAPACK 5.1.0 Build 20250430, supports LAPACK 3.12.0; mapped=/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libaoclutils.so:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libblis-mt.so.5.1.0:/home/k0156/k015600/opt/AMD/aocl/5.1.0/gcc/lib_LP64/libflame.so:/usr/lib64/libgomp.so.1.0.0`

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
Spread guide (computed from this run's own rows): per-engine between-start range median 4.39%, worst 65.71% among cells of 1 us or more (a sub-microsecond row is timer and scheduler jitter, not kernel time); 19 of 40 engine cells exceed 5% and carry `!`; median within-process relative SD 2.33%. A cell whose `±`, `W` or between-start range (the magnitude behind `!` and `p`) is as large as the difference you are reading is not evidence of a regression.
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

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 89.7445 ± 18.7844 (W 0.565019) | 66.962 ± 13.0047 (W 2.76966) | · | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 5058.54 ± 348.65 (W 217.162) | 2810.52 ± 235.415 (W 63.2935) | 🔴 colmat 1.80× slower than `lapack-aocl` | `!` between-start range over 5% |

## gemm-ohtaka, c64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `gemm/2048x2048x2048/b1` | 101.067 ± 9.77253 (W 3.32434) | 48.2327 ± 8.04612 (W 11.1772) | 🔴 colmat 2.10× slower than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `gemm/8192x8192x8192/b1` | 4535.78 ± 323.707 (W 418.124) | 2151.32 ± 234.727 (W 379.2) | 🔴 colmat 2.11× slower than `lapack-aocl` | `!` between-start range over 5% |

## linalg-ohtaka, c64, f order, 64T (CPU 0-63, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 39.0946 ± 1.43947 (W 2.02902) | 74.4782 ± 21.2938 (W 93.7854) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 56.5364 ± 1.37221 (W 0.490513) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2303.35 ± 21.5186 (W 12.8341) | 3780.06 ± 475.419 (W 1017.24) | 🔵 colmat 1.64× faster than `lapack-aocl` (marginal: spread 0.69 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 2516.16 ± 18.9528 (W 22.1372) | - | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 106.516 ± 4.0518 (W 1.31358) | 194.778 ± 0.330391 (W 5.46071) | 🔵 colmat 1.83× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 140.677 ± 0.684078 (W 0.510629) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 6543.51 ± 1262.57 (W 206.169) | 10633 ± 182.148 (W 801.764) | 🔵 colmat 1.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `lu/n8192/b1 [api-inclusive]` | 7244.4 ± 117.466 (W 47.766) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 107.589 ± 1.18586 (W 0.27004) | 2002.99 ± 429.338 (W 1050.14) | 🔵 colmat 18.62× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n8192/b1` | 7663.75 ± 24.2356 (W 48.865) | 69310.1 ± 1799.82 (W 3541.62) | 🔵 colmat 9.04× faster than `lapack-aocl` |  |

## linalg-ohtaka, c64, f order, 128T (CPU 0-127, allocated, verified in the measured process)

| case | colmat (ms) | lapack-aocl (ms) | vs `lapack-aocl` | notes |
|---|---|---|---|---|
| `cholesky/n2048/b1` | 70.8386 ± 2.36803 (W 1.31695) | 4500.78 ± 1167.9 (W 810.764) | 🔵 colmat 63.54× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n2048/b1 [api-inclusive]` | 95.0754 ± 0.469595 (W 0.913286) | - | - | `*` one row has no measurement here |
| `cholesky/n8192/b1` | 2690.08 ± 24.8896 (W 17.3182) | 11549.4 ± 5366.56 (W 3563.78) | 🔵 colmat 4.29× faster than `lapack-aocl` (marginal: spread 0.86 of the difference) | `!` between-start range over 5%; `p` position effect over 5% |
| `cholesky/n8192/b1 [api-inclusive]` | 3267.25 ± 7.89199 (W 74.5199) | - | - | `*` one row has no measurement here |
| `lu/n2048/b1` | 172.872 ± 1.69813 (W 1.27308) | 213.862 ± 7.91426 (W 5.63323) | 🔵 colmat 1.24× faster than `lapack-aocl` | `!` between-start range over 5% |
| `lu/n2048/b1 [api-inclusive]` | 209.671 ± 0.206972 (W 1.4771) | - | - | `*` one row has no measurement here |
| `lu/n8192/b1` | 9780.83 ± 279.72 (W 4478.21) | 7031.22 ± 60.0965 (W 138.737) | `?` not evidence vs `lapack-aocl`: a row's `W` is as large as the difference (rerun) |  |
| `lu/n8192/b1 [api-inclusive]` | 18925.3 ± 105.738 (W 312.551) | - | - | `*` one row has no measurement here |
| `qr_factor/n2048/b1` | 181.404 ± 9.15285 (W 2.52289) | 11842.5 ± 657.48 (W 1212.59) | 🔵 colmat 65.28× faster than `lapack-aocl` | `!` between-start range over 5%; `p` position effect over 5% |
| `qr_factor/n8192/b1` | 10204.6 ± 201.279 (W 70.4728) | 118196 ± 912.296 (W 3345.58) | 🔵 colmat 11.58× faster than `lapack-aocl` |  |

Repeated process sets describe observed repeatability under the recorded order schedule; they are not a paired baseline/candidate experiment and do not establish equal performance between engines.

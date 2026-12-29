`f1c1946126f400d4120e4d78eba4329fefdadaec` (before) vs `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2` (after)

# p340.2: evo2 before/after GEMM rows for `t4a-private-gemm-x86` 0.1.35

Status: complete — **48 pairs** (6 shapes x 2 dtypes x 4 thread counts) accepted on `evo2`
(`EVO-X2`). All 48 before/after checksums are bit-identical. **The acceptance condition for
`tensor4all/t4a-private-gemm-x86#67` (nothing more than 3 % slower anywhere) is NOT met:**
**41 pairs are within +3 % (after/before <= 1.03); 7 pairs are above +3 %** and are listed
below. In particular the 1T `c64` `256x256x32` row is **+4.21 %** (before 190.125-190.432 us
vs after 196.204-199.291 us, non-overlapping sample ranges) for core.

## Request and record location

Core's bench ask (`lead-tensor4all-core` work room, 2026-12-29): evo2 before/after rows for
`t4a-private-gemm-x86` 0.1.35 — 0.1.34 against `main`, GEMM `f64` and `c64`, small to large,
1/4/8/16 threads, not more than 3 % slower anywhere; rows to post on the version PR before its
merge. Core named no exact shape list, CPU sets or record repository. The default record
repository `tensor4all/colmat-benchmark` is used, in its `data/probes/<probe>/` layout. The shape
grid below (small to large squares plus the two PR #65 shapes) and the evo2 allocated CPU sets
(`0`, `0-3`, `0-7`, `0-15`) were chosen for this record.

## Pinned revisions

- Before (`v0.1.34` tag): `f1c1946126f400d4120e4d78eba4329fefdadaec`.
- After (`main`): `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2`.
- Branch / main note: `main` contains `v0.1.34` (ahead 6, behind 0). The version PR #67 head
  `ea0bf06373161763c7e5eb5bdef2b5cc07afe178` is a version-only change on `main`, so measuring
  `main` is the after state.

## Cells and method

- Shapes (label uses `m x k x n`; the TSV columns give `m`, `n`, `k`):
  `64x64x64`, `256x256x256`, `1024x1024x1024`, `2048x2048x2048`, `2676x256x256` (m=2676, n=256,
  k=256), `256x256x32` (m=256, k=256, n=32; i.e. `n`=32, `k`=256 in `rows.tsv`).
- Types: `f64` and `c64`, column-major operands, `Accum::Replace`, `DstKind::Full`,
  `IType::U64`, `InstrSet::Avx512`.
- Entry: public `gemm_with` with a persistent `Fork` of `threads` participants. The caller runs
  participant 0 and a rayon pool of `threads - 1` workers runs the rest via `pool.in_place_scope`
  (width 1 runs inline). The `--check` self-check verifies that exactly 1/4/8/16 distinct threads
  execute `f` for 1/4/8/16 participants (using a barrier so the calls are resident at once).
- Threads and CPU sets: 1T `0`, 4T `0-3`, 8T `0-7`, 16T `0-15`; placement `allocated` via
  `srun --ntasks=1 --cpus-per-task=<threads> --exact` inside `sbatch --exclusive` on partition
  `perf`.
- Timing: 7 samples per cell; each sample is at least 50 ms (iteration count calibrated after a
  100 ms warm-up); median reported. `scaling_cur_freq` is read after each timed sample for the
  allowed CPUs; `rows.tsv` carries the median MHz. Raw cell TSVs also carry min/max MHz;
  `mhz_min` reads 2000 MHz in 15 of the 72 rows at 4T+ (14 of 24 16T rows and 1 of 24 8T rows),
  while all medians are 2957.0-2979.2 MHz.
- Idle gate: `harness/idle_cpus.py check <cpus> --seconds 3 --max-busy 0.05 --own $$` before and
  after every cell. All accepted cells passed; the pre/post logs for all 16 accepted cells
  (32 logs) are in `logs/idle-gate/` (`idle-*-r5-*` for the r5 4T/8T/16T cells, untagged
  `idle-*-*-1` for the r3 1T cells). The 16T cells run with no ssh activity on evo2 during the
  job (an ssh session on evo2 is confined to CPUs 14-15 and would disturb the 16T set).

## Host

- `EVO-X2`, AMD Ryzen AI MAX+ 395 (Zen 5, AVX-512), 16 CPUs, SMT off, governor `performance`,
  boost `0`, L3 domains `0-7` and `8-15`, 3 GHz max. `rustc`/`cargo` 1.100.0, no `RUSTFLAGS`, no
  `target-cpu=native`. Full facts: `results/host-facts.txt`; binary hashes:
  `results/binaries.sha256` (build 8873 binaries; the four retained r3 1T cells ran the 8810
  binaries); self-checks (`--check`: fork thread count for 1/4/8/16, plus the
  naive-product correctness check, both dtypes, 1T and 4T): `logs/self-check-before.log`,
  `logs/self-check-after.log`.

## Result summary

`rows.tsv` has one row per pair (40-hex revision columns first); `comparison.md` renders the
full table; `cells.json` has the machine-readable metadata; `cells/*.tsv` are the accepted raw
cell rows.

- 41/48 pairs: after/before <= 1.03.
- 7/48 pairs above +3 %:

| dtype | shape | threads | before (ms) | after (ms) | after/before | absolute diff |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `c64` | `256x256x32` | 8 | 0.042444 | 0.046800 | 1.1026 | 4.4 us |
| `c64` | `256x256x32` | 4 | 0.078863 | 0.086821 | 1.1009 | 8.0 us |
| `f64` | `2676x256x256` | 16 | 0.633045 | 0.663600 | 1.0483 | 30.6 us |
| `c64` | `256x256x32` | 1 | 0.190230 | 0.198243 | 1.0421 | 8.0 us |
| `c64` | `256x256x256` | 16 | 0.216713 | 0.225578 | 1.0409 | 8.9 us |
| `c64` | `256x256x256` | 8 | 0.220675 | 0.229150 | 1.0384 | 8.5 us |
| `c64` | `2676x256x256` | 8 | 1.965673 | 2.034674 | 1.0351 | 69.0 us |

The remaining 41 cells are within 3 %. The non-16T rows above are the five `c64` rows at 1T/4T/8T
(`256x256x32` at 1T/4T/8T, `256x256x256` 8T, `2676x256x256` 8T); the two 16T rows above are
`f64 2676x256x256` and `c64 256x256x256`.

## Job log and discarded runs

Final accepted jobs:

- `8873` build r5 (both revisions, self-check including the 1/4/8/16 distinct-thread check) —
  COMPLETED.
- `8874`-`8879` (`f64` 4T/8T/16T before/after, r5), `8880`-`8885` (`c64` 4T/8T/16T
  before/after, r5) — COMPLETED.
- `8811`/`8812` (`f64` 1T before/after) and `8819`/`8820` (`c64` 1T before/after) from r3 —
  COMPLETED (1T runs inline on the caller, unaffected by the r3 pool-thread bug).

Excluded/discarded:

- `8745` build attempt 1 failed: the probe dependency key was `private_gemm_x86` instead of
  `package = "t4a-private-gemm-x86"`. Cells `8746`-`8761` failed **before measuring**:
  `cell.sbatch` exits at its preconditions (`test -x bin/probe-<rev>` and
  `test -s correctness-passed.stamp`), so they produced no result TSV and no idle log.
- `8763` + `8764`-`8779` (r1) and `8781`-`8796` (r2) are discarded. The r1/r2 probe source was
  not retained (overwritten on evo2 by the r3 rebuild and never committed); their raw c64
  1024x1024x1024 scaling (4T 3.94x/3.96x and 8T 7.53x/7.84x vs 1T) shows N threads executed,
  consistent with `pool.scope` over a pool of N threads where the caller waits, so the old
  "N pool threads + caller = N+1" reason was wrong. They are discarded because the ssh wait loop
  on CPUs 14-15 disturbed the 16T cells (r1 16T and r2 after-c64-16 failed its post idle gate),
  they used 5 reps instead of 7, and they were superseded by the fixed-probe r5 run.
- r3 build `8810` used `pool.scope` with `num_threads(n - 1)`, so only N-1 threads executed `f`
  at 4T/8T/16T. Its 4T/8T cells `8813`-`8816` and `8821`-`8824` are discarded; its 16T cells
  `8817`/`8818`/`8825`/`8826` are discarded (the f64 pair also failed the idle gate on CPUs
  14-15 from the ssh wait loop); the clean 16T cells `8840`-`8843` are discarded for the same
  N-1 probe. Its 1T cells `8811`/`8812`/`8819`/`8820` remain accepted.
- r4 build `8858` failed the new fork-thread self-check: without a barrier the tiny `f` calls
  could run sequentially on one worker (`threads=4` saw 2 distinct threads). Its pending cells
  `8859`-`8870` were cancelled with `scancel` before running. A barrier was added to the
  self-check; r5 build `8873` passed.

The build job gates the cells with `afterok` and cells chain with `afterany`; no job was held.
Job list: `jobs.tsv`.

## Harness

`harness/probe/` is the Rust probe; `harness/build.sbatch`, `harness/cell.sbatch`,
`harness/submit_chain.sh`, `harness/submit_repeat.sh`, `harness/submit_16t.sh` and
`harness/submit_remeasure.sh` are the Slurm scripts; `harness/idle_cpus.py` is the repository's
idle checker copied from `benchmarks/scripts/idle_cpus.py`. Raw run outputs remain under
`~/work/gemm-x86/` on evo2.

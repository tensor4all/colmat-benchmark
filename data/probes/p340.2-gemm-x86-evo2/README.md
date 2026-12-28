# p340.2: evo2 before/after GEMM rows for `t4a-private-gemm-x86` 0.1.35

Status: complete — **48 pairs** (6 shapes x 2 dtypes x 4 thread counts) accepted on `evo2`
(`EVO-X2`). All 48 before/after checksums are bit-identical. **41 pairs are within +3 %
(after/before <= 1.03); 7 pairs are above +3 %** and are listed below. The rows are ready for
`tensor4all/t4a-private-gemm-x86#67` (Release 0.1.35).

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
  participant 0 and a rayon pool of `threads - 1` workers runs the rest (width 1 runs inline).
- Threads and CPU sets: 1T `0`, 4T `0-3`, 8T `0-7`, 16T `0-15`; placement `allocated` via
  `srun --ntasks=1 --cpus-per-task=<threads> --exact` inside `sbatch --exclusive` on partition
  `perf`.
- Timing: 7 samples per cell; each sample is at least 50 ms (iteration count calibrated after a
  100 ms warm-up); median reported. `scaling_cur_freq` is read after each timed sample for the
  allowed CPUs; `rows.tsv` carries the median MHz. Raw cell TSVs also carry min/max MHz; a rare
  post-sample idle reading of 2000 MHz can appear in `mhz_min`, while all medians are
  2959-2981 MHz.
- Idle gate: `harness/idle_cpus.py check <cpus> --seconds 3 --max-busy 0.05 --own $$` before and
  after every cell. All accepted cells passed. The 16T cells run with no ssh activity on evo2
  during the job (an ssh session on evo2 is confined to CPUs 14-15 and would disturb the 16T set).

## Host

- `EVO-X2`, AMD Ryzen AI MAX+ 395 (Zen 5, AVX-512), 16 CPUs, SMT off, governor `performance`,
  boost `0`, L3 domains `0-7` and `8-15`, 3 GHz max. `rustc`/`cargo` 1.100.0, no `RUSTFLAGS`, no
  `target-cpu=native`. Full facts: `results/host-facts.txt`; binary hashes:
  `results/binaries.sha256`; self-checks (`--check` against a naive product, both dtypes, 1T and
  4T): `logs/self-check-before.log`, `logs/self-check-after.log`.

## Result summary

`rows.tsv` has one row per pair; `comparison.md` renders the full table; `cells.json` has the
machine-readable metadata; `cells/*.tsv` are the accepted raw cell rows.

- 41/48 pairs: after/before <= 1.03.
- 7/48 pairs above +3 %:

| dtype | shape | threads | before (ms) | after (ms) | after/before | absolute diff |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| `c64` | `256x256x32` | 1 | 0.190230 | 0.198243 | 1.0421 | 8.0 us |
| `c64` | `256x256x32` | 8 | 0.045358 | 0.048368 | 1.0664 | 3.0 us |
| `c64` | `1024x1024x1024` | 16 | 7.599102 | 7.848363 | 1.0328 | 249 us |
| `c64` | `256x256x32` | 16 | 0.060733 | 0.066968 | 1.1027 | 6.2 us |
| `c64` | `2676x256x256` | 16 | 1.670510 | 1.729054 | 1.0350 | 58.5 us |
| `f64` | `1024x1024x1024` | 16 | 2.476109 | 2.598876 | 1.0496 | 123 us |
| `f64` | `2048x2048x2048` | 16 | 16.374014 | 16.957863 | 1.0357 | 584 us |

The remaining cells are within 3 %. All other 1T/4T/8T cells, including all large shapes, are
within 3 % (the two small `c64 256x256x32` 1T/8T rows above are the only non-16T exceptions).

## Job log and discarded runs

Final accepted jobs:

- `8810` build (both revisions, self-check) — COMPLETED.
- `8811`-`8816` (`f64` 1T/4T/8T before/after), `8819`-`8824` (`c64` 1T/4T/8T before/after) — COMPLETED.
- `8840`-`8843` (`f64`/`c64` 16T before/after, clean run) — COMPLETED.

Excluded/discarded:

- `8745` build attempt 1 failed: the probe dependency key was `private_gemm_x86` instead of
  `package = "t4a-private-gemm-x86"`; cells `8746`-`8761` ran without a correctness stamp and are
  discarded.
- `8763` + `8764`-`8779` (r1) and `8781`-`8796` (r2) were discarded: the first probe Fork ran N
  pool threads plus the caller (N+1 runnable threads at 16T), and the ssh wait loop used during
  those chains was confined to CPUs 14-15 and disturbed the 16T set.
- `8817`/`8818` (`r3` f64 16T) failed the idle gate on CPUs 14-15 (the ssh wait loop); `8825`/`8826`
  (`r3` c64 16T) passed the gate but were replaced by the clean 16T run `8842`/`8843`.

All jobs are chained with `afterany` only; no job was held or cancelled. Job list: `jobs.tsv`.

## Harness

`harness/probe/` is the Rust probe; `harness/build.sbatch`, `harness/cell.sbatch`,
`harness/submit_chain.sh`, `harness/submit_repeat.sh`, `harness/submit_16t.sh` are the Slurm
scripts; `harness/idle_cpus.py` is the repository's idle checker copied from
`benchmarks/scripts/idle_cpus.py`. Raw run outputs remain under `~/work/gemm-x86/` on evo2.

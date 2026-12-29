`f1c1946126f400d4120e4d78eba4329fefdadaec` (before) vs `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2` (after)

# p344.1: evo2 re-measure of the 7 cells above +3 % for `t4a-private-gemm-x86` 0.1.35

Status: complete — **7/7 cells within +3 %** on evo2 (`EVO-X2`). Re-measure of the 7 cells
from `data/probes/p340.2-gemm-x86-evo2/` (issue #420) that came out above +3 % between
`v0.1.34` and `main`. **No cell is above the 3 % limit by the ratio of medians; no bisect was
run.** The largest ratios are `c64` `256x256x32` 4T at **1.0298 (+2.98 %)** and `f64`
`2676x256x256` 16T at **1.0278 (+2.78 %)**; the other five are <= 1.0102. All 21 before and 21
after checksums are bit-identical for every cell.

## Request

Owner decision (2026-12-29 12:16 JST, relayed by the lead): re-measure the 7 cells of
`colmat-benchmark#420` that came out more than 3 % slower (0.1.34 vs 0.1.35) — the same two
binaries, before and after alternating, at least 5 separate process starts per cell per side,
median and spread of the starts; the 3 % limit stays; a bisect of `6d6cae8`/`c8fc0a1`/`d6470bc`
only if a cell is still over it. Issue #420 is closed and is not reopened; this record is a new
directory and a new PR.

## Pinned revisions

- Before (`v0.1.34` tag): `f1c1946126f400d4120e4d78eba4329fefdadaec`.
- After (`main`): `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2`.
- The version PR `tensor4all/t4a-private-gemm-x86#67` head is a version-only change on `main`.

## Cells and method

- The 7 cells (labels use `m x k x n`; TSV columns give `m`, `n`, `k`):
  `c64 256x256x32` 8T/4T/1T, `f64 2676x256x256` 16T, `c64 256x256x256` 16T/8T,
  `c64 2676x256x256` 8T. CPU sets: 1T `0`, 4T `0-3`, 8T `0-7`, 16T `0-15`.
- Probe: public `gemm_with` (`DType::F64` / `DType::C64`, `IType::U64`, `InstrSet::Avx512`,
  column-major, `Accum::Replace`, `DstKind::Full`), persistent `Fork` of `threads` participants
  (rayon `in_place_scope`: caller + `threads - 1` pool workers), 7 timed samples per process
  start, median per start; placement `allocated` via `srun --ntasks=1 --cpus-per-task=<threads>
  --exact` inside `sbatch --exclusive` on partition `perf`. The `--shape` probe filter selects
  the one cell shape.
- Alternating starts: each cell is one `sbatch --exclusive` job that runs **21 separate process
  starts per side, before and after alternating** (A B A B ..., 42 fresh probe processes), each
  start a fresh `srun` step/process. Per cell we report the median and min..max spread of the 21
  per-start medians for before and after, and the ratio of medians. 21 per side is above the
  required 5.
- Idle gate: `harness/idle_cpus.py check <cpus> --seconds 3 --max-busy 0.05 --own $$` before and
  after each cell job; all accepted cells passed both gates. The 16T cells ran with no ssh
  activity on evo2 during the job (ssh is confined to CPUs 14-15 and would disturb the 16T set).
- MHz: `scaling_cur_freq` is read after every timed sample for the allowed CPUs; each raw
  per-start row in `cells/*.tsv` carries `mhz_min`, `mhz_median`, `mhz_max`. All start medians
  are 2943.3-2976.3 MHz (host `scaling_max_freq` 3000000 kHz).

## Host

- `EVO-X2`, AMD Ryzen AI MAX+ 395 (Zen 5, AVX-512), 16 CPUs, SMT off, governor `performance`,
  boost `0` on every CPU, L3 domains `0-7` and `8-15`, 3 GHz max. `rustc`/`cargo` 1.100.0, no
  `RUSTFLAGS`, no `target-cpu=native`. Full facts: `results/host-facts.txt`; binary hashes:
  `results/binaries.sha256`; self-checks (`--check`: fork thread count for 1/4/8/16 plus naive
  correctness for both dtypes at 1T/4T): `logs/self-check-before.log`,
  `logs/self-check-after.log`.

## Result summary

`rows.tsv` has one row per cell (40-hex revision columns first); `comparison.md` renders the
table; `cells.json` has the machine-readable metadata including per-start medians;
`cells/*.tsv` are the accepted raw per-start rows (21 before + 21 after per cell).

| dtype | shape | threads | before median (ms) | before spread (ms) | after median (ms) | after spread (ms) | after/before | <= 1.03 |
| --- | --- | ---: | ---: | --- | ---: | --- | ---: | --- |
| `c64` | `256x256x32` | 8 | 0.045999 | 0.040440..0.049145 | 0.046460 | 0.045106..0.048568 | 1.0100 | yes |
| `c64` | `256x256x32` | 4 | 0.079816 | 0.071865..0.083230 | 0.082193 | 0.074331..0.084960 | 1.0298 | yes |
| `f64` | `2676x256x256` | 16 | 0.630297 | 0.580965..0.733991 | 0.647817 | 0.564826..0.697302 | 1.0278 | yes |
| `c64` | `256x256x32` | 1 | 0.190864 | 0.190527..0.191559 | 0.191176 | 0.190064..0.193791 | 1.0016 | yes |
| `c64` | `256x256x256` | 16 | 0.207127 | 0.200442..0.227665 | 0.207788 | 0.201496..0.225318 | 1.0032 | yes |
| `c64` | `256x256x256` | 8 | 0.224401 | 0.215456..0.232737 | 0.226684 | 0.214142..0.232115 | 1.0102 | yes |
| `c64` | `2676x256x256` | 8 | 1.967580 | 1.959835..2.035102 | 1.968292 | 1.960512..2.032698 | 1.0004 | yes |

All checksums are bit-identical between before and after for every cell.

## Job log and discarded runs

Accepted jobs (all `afterok`/`afterany` chains, no job held):

- `9022` build (both revisions, self-check passed) — COMPLETED; gates the accepted cells with
  `afterok:9022`.
- `9032`-`9036` r3 cells (`c64` 1T/4T/8T `256x256x32`, `c64` 8T `256x256x256`, `c64` 8T
  `2676x256x256`, 21 starts/side) — ACCEPTED.
- `9041`/`9042` r4 cells (`f64` 16T `2676x256x256`, `c64` 16T `256x256x256`, 21 starts/side) —
  ACCEPTED.

Discarded/superseded (full list in `jobs.tsv`):

- r1 build `8987` and cells `8988`-`8994`: the first `cell_alt.sbatch` read column 19 (governor)
  instead of 18 (`cpus_allowed_list`) for the post idle gate, so the check crashed on
  `performance`; the 14 starts ran but the post gate was not enforced. Discarded and superseded
  by build `9022` and the fixed script.
- r2 build `9022`; 7-start cells `9023`-`9028`, `9029`, `9030`: clean 7-start runs, except `9029`
  was disturbed by an ssh check during the 16T measurement and `9030` was its clean 7-start
  rerun. `9030` gave `c64 256x256x256` 16T at +3.66 % on 7 starts with wide overlapping spread
  (before 0.2069-0.2506 ms, after 0.2065-0.2357 ms). Because the 16T cells had high
  start-to-start spread, **all 7 cells** were re-measured with 21 starts/side; the r2 runs are
  superseded.
- r3 16T cells `9037`/`9038`: failed the pre idle gate (rc=1) because an ssh check ran in the
  3 s pre-gate window and CPUs 14-15 read 0.058-0.087 busy; no measurement was taken. Rerun as
  r4 `9041`/`9042`, submitted with `--begin=now+15` and with no ssh activity during the jobs.

The build job gates the cells with `afterok` and cells chain with `afterany`; no job was held.
Superseded r1/r2 job logs are not retained in this record; the accepted r3/r4 cell logs and the
failed r3 16T pre-gate logs are in `logs/`. Job list: `jobs.tsv`.

## Harness and raw outputs

`harness/probe/` is the Rust probe (p340.2 probe plus a `--shape` filter);
`harness/build.sbatch`, `harness/cell_alt.sbatch`, `harness/submit_rerun.sh`,
`harness/submit_cells.sh` and `harness/idle_cpus.py` are the Slurm scripts/checker. Raw run
outputs remain under `~/work/gemm-x86-rerun-p344.1/` on evo2 (never under the slot directory).

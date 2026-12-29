# p344.1 before/after comparison — `t4a-private-gemm-x86` on evo2

- Before (`v0.1.34`): `f1c1946126f400d4120e4d78eba4329fefdadaec`
- After (`main`): `d6470bc905db4d3c76bcd39b4d3f7654052cb7d2`
- Host: `EVO-X2`, 16 CPUs, SMT off, governor `performance`, boost `0`
- Probe: public `gemm_with` (`DType::F64` / `DType::C64`, `IType::U64`, `InstrSet::Avx512`, column-major, `Accum::Replace`), persistent `Fork` with `threads` participants (rayon `in_place_scope`; self-check verifies `threads` distinct threads), 7 timed samples per process start, median per start; placement `allocated` via `srun --ntasks=1 --cpus-per-task=<threads> --exact` inside `sbatch --exclusive` on partition `perf`.
- Re-measure: 7 cells of p340.2 (#420) that came out above +3 %. Each cell job runs **21 separate process starts per side, alternating before/after** (A B A B ...), each start a fresh process. Reported per cell: median and min..max spread of the 21 per-start medians, ratio of medians.
- Cells above +3 %: **0/7** (all ratios of medians <= 1.03).

## Summary table

| dtype | shape (m x k x n) | threads | CPU set | starts/side | before median (ms) | before spread (ms) | after median (ms) | after spread (ms) | after/before | before GF/s | after GF/s | before MHz (start medians) | after MHz (start medians) | checksum | <= 1.03 | job |
| --- | --- | ---: | --- | ---: | ---: | --- | ---: | --- | ---: | ---: | ---: | --- | --- | --- | --- | ---: |
| `c64` | `256x256x32` | 8 | `0-7` | 21 | 0.045999 | 0.040440..0.049145 | 0.046460 | 0.045106..0.048568 | 1.0100 | 364.7 | 361.1 | 2959.5..2968.8 | 2958.7..2970.8 | equal | yes | 9034 |
| `c64` | `256x256x32` | 4 | `0-3` | 21 | 0.079816 | 0.071865..0.083230 | 0.082193 | 0.074331..0.084960 | 1.0298 | 210.2 | 204.1 | 2953.1..2962.5 | 2954.9..2960.4 | equal | yes | 9033 |
| `f64` | `2676x256x256` | 16 | `0-15` | 21 | 0.630297 | 0.580965..0.733991 | 0.647817 | 0.564826..0.697302 | 1.0278 | 556.5 | 541.4 | 2951.0..2974.7 | 2943.3..2976.3 | equal | yes | 9041 |
| `c64` | `256x256x32` | 1 | `0` | 21 | 0.190864 | 0.190527..0.191559 | 0.191176 | 0.190064..0.193791 | 1.0016 | 87.9 | 87.8 | 2961.4..2975.4 | 2960.9..2971.9 | equal | yes | 9032 |
| `c64` | `256x256x256` | 16 | `0-15` | 21 | 0.207127 | 0.200442..0.227665 | 0.207788 | 0.201496..0.225318 | 1.0032 | 648.0 | 645.9 | 2960.9..2968.8 | 2962.5..2968.7 | equal | yes | 9042 |
| `c64` | `256x256x256` | 8 | `0-7` | 21 | 0.224401 | 0.215456..0.232737 | 0.226684 | 0.214142..0.232115 | 1.0102 | 598.1 | 592.1 | 2964.1..2972.3 | 2960.9..2976.4 | equal | yes | 9035 |
| `c64` | `2676x256x256` | 8 | `0-7` | 21 | 1.967580 | 1.959835..2.035102 | 1.968292 | 1.960512..2.032698 | 1.0004 | 713.1 | 712.8 | 2958.3..2972.5 | 2958.7..2971.6 | equal | yes | 9036 |

Per-start raw rows (start index, per-start median/min/max ns, MHz min/median/max, checksum, CPU set, job) are in `cells/*.tsv`. All 21 before and 21 after checksums are bit-identical for every cell.

## Result

- 7/7 cells are within +3 % by the ratio of medians; none is above the limit.
- The largest ratio is `c64` `256x256x32` 4T at **1.0298 (+2.98 %)** (before 0.079816 ms, after 0.082193 ms); next is `f64` `2676x256x256` 16T at **1.0278 (+2.78 %)**.
- The other five cells are <= 1.0102. No bisect was run, per the instruction.

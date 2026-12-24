# `p247-tall-tiny` Measurement Archive (`colmat-rs#472` / `colmat-rs#438`)

Isolated `evo2-zen5-16c-smt-off` before/after measurement of the 9-shape `p247-tall-tiny` f64 column-major 1T GEMM grid immediately above the old `m*n*k <= 16^3` (4096) `nano_gemm` volume gate.

## Provenance and dependency

- **Before (`colmat-rs`)**: `64de0de38e1df81060ea2572d83521b9cc865b87` (binary SHA-256 `a2d6c7bf60c7209f3224965df73cece93ac128b8f7fc4cb09bd8ea29f2233368`)
- **After (`colmat-rs#472`)**: `b901fd87bc7cad8896f9bddc6b8a117a74b935ec` (binary SHA-256 `ddd634293961a925c26b7b7f13611d684228669353609ce568bd737e5c39010c`)
- **Upstream `faer`**: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`, `0.24.4`)
- **Harness dependency**: requires PR #366 (`p247-tiny-vendor-threads`, head `e3d8cfbbdb25b15148394d4cc31b218da7b2116d`), which sets `vendor_threads = Some(rayon_threads)` in `fbench` `emit()` when `vendor::NAME == "none"`. These rows were measured on the evo2 staging checkout `021551e9b601b279c4ac3f832eb67323f3f60ad1` carrying the identical `emit()` runtime fix, `benchmarks/campaign.yaml` `--vendor none`, and `p247-tall-tiny.yaml`.
- **`campaign_toolkit`**: `ec01be2a6729722109f117e8b645999f044fb1a8`
- **Host / profile**: `EVO-X2` (`x86_64`, AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, `nproc=16`, `Cpus_allowed_list=0-15`, SMT off (`smt/active=0`), `boost=0` (per-CPU all zero), `governor=performance`, `scaling_max_freq=3000000` kHz, `-C target-cpu=default`.
- **Placement**: `1T` measured on `cpu_set=0` (allocated, verified in `<csv>.affinity`), observer pinned to `8-15` (second L3 domain). One shape (before + after) per exclusive Slurm job on partition `perf` (`sbatch --exclusive -c 16`).
- **Measuring parameters** (`run.sbatch`, separate from PR #366): `--engines colmat --reps 5 --aa 3 --prime-ms 2500` (v2 timing policy, 3 independent processes × 5 chronological calls per arm; `--prime-ms 2500` ensures >= 2 sysfs frequency samples per round at 1 s sampling).
- **Validation**: all 18 `run.yaml` manifests (9 before + 9 after) passed `scripts/validate_run.py` with `ok`, `below_floor_count=0` (floor 2850 MHz), `rayon_threads=1`, `vendor_threads=1`.

## Results (all 9 shapes)

Geometric mean speedup (`before / after`) across the 9 shapes: **1.353x**.

| shape (`m×k×n`) | vol | Slurm job | host / nproc / `cpu_set` | before med ± SD (µs) | before MHz (min / med / mean) | after med ± SD (µs) | after MHz (min / med / mean) | before / after | `validate_run` |
|---|---:|---:|---|---:|---|---:|---|---:|---|
| `1025x2x2` | 4100 | `1945` | `EVO-X2` / 16 / `0` | `0.490 ± 0.012` | `2970.28 / 2973.28 / 2973.03` | `0.300 ± 0.006` | `2974.13 / 2975.45 / 2975.55` | **1.633x** | `ok` (both) |
| `683x3x2` | 4098 | `1946` | `EVO-X2` / 16 / `0` | `0.410 ± 0.017` | `2962.59 / 2966.18 / 2965.78` | `0.270 ± 0.006` | `2966.28 / 2969.25 / 2968.50` | **1.519x** | `ok` (both) |
| `513x4x2` | 4104 | `1947` | `EVO-X2` / 16 / `0` | `0.370 ± 0.010` | `2959.24 / 2963.86 / 2965.54` | `0.280 ± 0.049` | `2967.44 / 2976.42 / 2975.43` | **1.321x** | `ok` (both) |
| `683x2x3` | 4098 | `1948` | `EVO-X2` / 16 / `0` | `0.400 ± 0.006` | `2977.56 / 2978.83 / 2978.92` | `0.270 ± 0.015` | `2979.51 / 2980.93 / 2981.15` | **1.481x** | `ok` (both) |
| `456x3x3` | 4104 | `1949` | `EVO-X2` / 16 / `0` | `0.360 ± 0.010` | `2976.80 / 2978.65 / 2978.20` | `0.260 ± 0.017` | `2982.45 / 2983.15 / 2983.31` | **1.385x** | `ok` (both) |
| `342x4x3` | 4104 | `1950` | `EVO-X2` / 16 / `0` | `0.320 ± 0.015` | `2976.71 / 2977.63 / 2978.33` | `0.260 ± 0.006` | `2982.36 / 2983.37 / 2983.19` | **1.231x** | `ok` (both) |
| `513x2x4` | 4104 | `2198` | `EVO-X2` / 16 / `0` | `0.390 ± 0.015` | `2972.81 / 2978.67 / 2977.12` | `0.270 ± 0.012` | `2978.37 / 2982.08 / 2982.26` | **1.444x** | `ok` (both) |
| `342x3x4` | 4104 | `2199` | `EVO-X2` / 16 / `0` | `0.330 ± 0.012` | `2979.73 / 2980.49 / 2980.65` | `0.260 ± 0.000` | `2976.59 / 2982.57 / 2982.16` | **1.269x** | `ok` (both) |
| `257x4x4` | 4112 | `2200` | `EVO-X2` / 16 / `0` | `0.300 ± 0.010` | `2975.58 / 2980.34 / 2980.19` | `0.300 ± 0.026` | `2977.09 / 2983.58 / 2982.55` | **1.000x** | `ok` (both) |

Note: all rows are under 20 µs (`dispatch-dominated`), so several cells carry the toolkit's `!` between-start range > 5% marker (expected at ~0.26–0.49 µs per call, where 10–30 ns between process starts exceeds 5%). Full per-round CSVs, affinity sidecars, frequency sidecars, guard logs, verification outputs, `run.yaml`, `report.md`, and Slurm logs are archived verbatim under `runs/` and `logs/`.

## Archived files

- `jobs-v2.tsv`: Slurm job map for all 9 validated shapes (`1945`–`1950`, `2198`–`2200`).
- `summary.tsv`: machine-readable summary of all 9 shapes (timings in µs, SD, W, range %, kHz min/med/mean, max temp, speedup ratios).
- `p247-tall-tiny.yaml`: exact suite declaration (`suite_sha256` `a0397ce8ebfb1b8a5ac0f4e1590dca6e9a576f7b58151bf649ec2e2fd6d6742a`).
- `run.sbatch`: exact Slurm batch script used for all 9 jobs.
- `runs/`: all 18 validated run directories (9 before + 9 after; rejected pre-fix job `1893` excluded).
- `logs/`: all 9 Slurm job stdout logs (`1945.out`–`1950.out`, `2198.out`–`2200.out`).

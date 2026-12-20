# B2 Stride Sensitivity Probes on `evo2` (2026-12-20)

- **colmat pin SHA (record `revisions.colmat`):** `7b9ad9af145a9ee61eff22def10fdc9453562398`
- **harness SHA (record `revisions.harness`):** `54bb82f514c3964c8b528d2111e2bdfdfd5aa6c2`
- **host_class (record field):** `x86_64-avx512-amd-ryzen-ai-max-395-w-radeon-8060s`
- **Host / guard fields per row** (from the record's or the cell manifest's `host` mapping only; a field neither carries is `not recorded`, never filled in):
  - `host`: not recorded (0/92 rows)
  - `nproc`: not recorded (0/92 rows)
  - `smt`: not recorded (0/92 rows)
  - `governor`: not recorded (0/92 rows)
  - `boost`: not recorded (0/92 rows)
  - `scaling_max_freq_khz`: not recorded (0/92 rows)
- **Slurm jobs:** 42 distinct `slurm_job_id` value(s) (`550..591`), one per cell; the allocation flags (e.g. `--exclusive`) are not recorded in the records; prebuild Slurm job `549` (given to the aggregator, not in the records)
- **Active-core peak MHz (record `freq_active_peak_min_khz`, 92/92 rows):** lowest per-cell minimum `2978.92 MHz`, highest per-cell minimum `2986.89 MHz` (every record passes the `2850 MHz` floor check of `probe_record.validate_probe_record`)
- **Highest active-core reading** (`frequency.raw_max_khz`, 34 job(s) with a `frequency` block): `2991.90 MHz`
- **Raw evidence on `evo2` (not tracked):** `~/work/cb-probes-2026-12-20/raw`

> **Frequency note:** `7645` sampled readings at `scaling_min_freq` = `2,000,000 kHz` (`frequency.idle_min_freq_khz`); counts from `frequency.idle_min_freq_readings`, taken once per job, across the 34 job(s) whose records carry a `frequency` block (76/92 records). Jobs without a `frequency` block (8: `551`, `553`, `554`, `555`, `556`, `557`, `558`, `559`) record only `freq_active_peak_min_khz`; their mean, raw min/max and idle-reading counts are not recorded and are left blank in `cells.csv`, not included in this total. Every cell verdict uses the active-core peak (`freq_active_peak_min_khz`).

## `colmat-rs#234` U-panel `trsm_unit_lower` (`b=16`) aliasing summary

| rev | job | order | ld=512 ns | ld=520 ns | 512/520 slowdown | ld=1024 ns | ld=1032 ns | 1024/1032 slowdown | ld=1023 ns | ld=1025 ns |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `c` | 380.0 | 320.0 | **1.19x** | 400.0 | 320.0 | **1.25x** | 360.0 | 370.0 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `f` | 700.0 | 340.0 | **2.06x** | 780.0 | 340.0 | **2.29x** | 380.0 | 420.0 |

## Grid `B2-trsm-upanel-234` (2 cell jobs, 12 records)

| rev | job | host | nproc | cpus | active_MHz | primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples |
|---|---:|---|---:|---|---:|---|---|---|---|---:|---|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-512` | 512 | `row-major-padded` | 380.0 | 10.78 | 30.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-520` | 520 | `row-major-padded` | 320.0 | 12.80 | 40.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-1023` | 1023 | `row-major-padded` | 360.0 | 11.38 | 20.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-1024` | 1024 | `row-major-padded` | 400.0 | 10.24 | 90.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-1025` | 1025 | `row-major-padded` | 370.0 | 11.07 | 40.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `552` | `not recorded` | not recorded | `0` | 2984.74 | `trsm_unit_lower` | `c` | `16x16x16` | `ld-1032` | 1032 | `row-major-padded` | 320.0 | 12.80 | 30.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-512` | 512 | `col-major-padded` | 700.0 | 5.85 | 80.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-520` | 520 | `col-major-padded` | 340.0 | 12.05 | 20.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-1023` | 1023 | `col-major-padded` | 380.0 | 10.78 | 20.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-1024` | 1024 | `col-major-padded` | 780.0 | 5.25 | 160.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-1025` | 1025 | `col-major-padded` | 420.0 | 9.75 | 50.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `550` | `not recorded` | not recorded | `0` | 2984.86 | `trsm_unit_lower` | `f` | `16x16x16` | `ld-1032` | 1032 | `col-major-padded` | 340.0 | 12.05 | 10.0 | 1005 |

## Grid `B2-stride-sensitivity` aliasing summary (`pad-0` vs `pad-8`, 8 cells)

| rev | job | primitive | order | shape | ld (pad-0) | pad-0 ns | ld (pad-8) | pad-8 ns | pad-0/pad-8 ratio |
|---|---:|---|---|---|---:|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `551` | `gemm` | `f` | `512x16x512` | 512 | 130106.0 | 520 | 124866.0 | 1.042x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `553` | `gemm` | `f` | `512x512x512` | 512 | 2953928.0 | 520 | 2952738.0 | 1.000x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `554` | `gemm` | `f` | `1024x16x1024` | 1024 | 524195.0 | 1032 | 504896.0 | 1.038x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `555` | `gemm` | `f` | `1024x1024x1024` | 1024 | 24072113.0 | 1032 | 23990806.0 | 1.003x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `556` | `trsm` | `f` | `512x16x512` | 512 | 92788.0 | 520 | 82698.0 | **1.122x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `557` | `trsm` | `f` | `512x512x512` | 512 | 3403104.0 | 520 | 1854332.0 | **1.835x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `558` | `trsm` | `f` | `1024x16x1024` | 1024 | 342459.0 | 1032 | 285276.5 | **1.200x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `559` | `trsm` | `f` | `1024x1024x1024` | 1024 | 19538309.0 | 1032 | 13365184.0 | **1.462x** |

## Grid `B2-stride-sensitivity` (8 cell jobs, 16 records)

| rev | job | host | nproc | cpus | active_MHz | primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples |
|---|---:|---|---:|---|---:|---|---|---|---|---:|---|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `551` | `not recorded` | not recorded | `0` | 2981.87 | `gemm` | `f` | `512x16x512` | `pad-0` | 512 | `col-major-pow2` | 130106.0 | 64.48 | 710.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `551` | `not recorded` | not recorded | `0` | 2981.87 | `gemm` | `f` | `512x16x512` | `pad-8` | 520 | `col-major-padded` | 124866.0 | 67.18 | 700.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `553` | `not recorded` | not recorded | `0` | 2981.70 | `gemm` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 2953928.0 | 90.87 | 12090.0 | 85 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `553` | `not recorded` | not recorded | `0` | 2981.70 | `gemm` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 2952738.0 | 90.91 | 14270.0 | 85 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `554` | `not recorded` | not recorded | `0` | 2982.01 | `gemm` | `f` | `1024x16x1024` | `pad-0` | 1024 | `col-major-pow2` | 524195.0 | 64.01 | 7420.0 | 481 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `554` | `not recorded` | not recorded | `0` | 2982.01 | `gemm` | `f` | `1024x16x1024` | `pad-8` | 1032 | `col-major-padded` | 504896.0 | 66.46 | 4369.0 | 495 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `555` | `not recorded` | not recorded | `0` | 2981.22 | `gemm` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 24072113.0 | 89.21 | 184869.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `555` | `not recorded` | not recorded | `0` | 2981.22 | `gemm` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 23990806.0 | 89.51 | 134886.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `556` | `not recorded` | not recorded | `0` | 2980.78 | `trsm` | `f` | `512x16x512` | `pad-0` | 512 | `col-major-pow2` | 92788.0 | 45.20 | 9580.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `556` | `not recorded` | not recorded | `0` | 2980.78 | `trsm` | `f` | `512x16x512` | `pad-8` | 520 | `col-major-padded` | 82698.0 | 50.72 | 4121.0 | 1005 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `557` | `not recorded` | not recorded | `0` | 2982.01 | `trsm` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 3403104.0 | 39.44 | 452620.5 | 79 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `557` | `not recorded` | not recorded | `0` | 2982.01 | `trsm` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 1854332.0 | 72.38 | 5810.0 | 135 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `558` | `not recorded` | not recorded | `0` | 2981.49 | `trsm` | `f` | `1024x16x1024` | `pad-0` | 1024 | `col-major-pow2` | 342459.0 | 48.99 | 9053.2 | 736 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `558` | `not recorded` | not recorded | `0` | 2981.49 | `trsm` | `f` | `1024x16x1024` | `pad-8` | 1032 | `col-major-padded` | 285276.5 | 58.81 | 2394.2 | 878 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `559` | `not recorded` | not recorded | `0` | 2981.73 | `trsm` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 19538309.0 | 54.96 | 1849279.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `559` | `not recorded` | not recorded | `0` | 2981.73 | `trsm` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 13365184.0 | 80.34 | 65528.5 | 55 |

## Grid `B2-stride-270` aliasing summary (`pad-0` vs `pad-8`, 32 cells)

| rev | job | primitive | order | shape | ld (pad-0) | pad-0 ns | ld (pad-8) | pad-8 ns | pad-0/pad-8 ratio |
|---|---:|---|---|---|---:|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `564` | `gemm` | `c` | `512x512x512` | 512 | 2946909.0 | 520 | 2941589.0 | 1.002x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `565` | `gemm` | `c` | `1023x1023x1023` | 1023 | 23754381.0 | 1031 | 23717564.0 | 1.002x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `566` | `gemm` | `c` | `1024x1024x1024` | 1024 | 23891407.0 | 1032 | 23763210.0 | 1.005x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `567` | `gemm` | `c` | `1025x1025x1025` | 1025 | 24556105.0 | 1033 | 24501418.0 | 1.002x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `560` | `gemm` | `f` | `512x512x512` | 512 | 2948009.0 | 520 | 2941984.5 | 1.002x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `561` | `gemm` | `f` | `1023x1023x1023` | 1023 | 23812311.0 | 1031 | 23727323.0 | 1.004x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `562` | `gemm` | `f` | `1024x1024x1024` | 1024 | 23912737.0 | 1032 | 23777712.0 | 1.006x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `563` | `gemm` | `f` | `1025x1025x1025` | 1025 | 24562977.0 | 1033 | 24472610.0 | 1.004x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `580` | `gemmt` | `c` | `512x512x512` | 512 | 1645939.0 | 520 | 1635919.0 | 1.006x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `581` | `gemmt` | `c` | `1023x1023x1023` | 1023 | 12700655.0 | 1031 | 12620646.0 | 1.006x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `582` | `gemmt` | `c` | `1024x1024x1024` | 1024 | 12786030.0 | 1032 | 12691543.0 | 1.007x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `583` | `gemmt` | `c` | `1025x1025x1025` | 1025 | 13028793.0 | 1033 | 12909197.0 | 1.009x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `576` | `gemmt` | `f` | `512x512x512` | 512 | 1624739.0 | 520 | 1619320.0 | 1.003x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `577` | `gemmt` | `f` | `1023x1023x1023` | 1023 | 12555090.0 | 1031 | 12500821.0 | 1.004x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `578` | `gemmt` | `f` | `1024x1024x1024` | 1024 | 12610428.0 | 1032 | 12540461.0 | 1.006x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `579` | `gemmt` | `f` | `1025x1025x1025` | 1025 | 13139612.0 | 1033 | 13066674.0 | 1.006x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `588` | `syrk` | `c` | `512x512x512` | 512 | 1707991.5 | 520 | 1636289.0 | 1.044x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `589` | `syrk` | `c` | `1023x1023x1023` | 1023 | 12601487.0 | 1031 | 12550127.0 | 1.004x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `590` | `syrk` | `c` | `1024x1024x1024` | 1024 | 12785340.0 | 1032 | 12501770.0 | 1.023x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `591` | `syrk` | `c` | `1025x1025x1025` | 1025 | 12775861.0 | 1033 | 12711643.0 | 1.005x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `584` | `syrk` | `f` | `512x512x512` | 512 | 2568500.0 | 520 | 1686457.0 | **1.523x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `585` | `syrk` | `f` | `1023x1023x1023` | 1023 | 13006865.0 | 1031 | 12876349.0 | 1.010x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `586` | `syrk` | `f` | `1024x1024x1024` | 1024 | 19653138.0 | 1032 | 12852060.0 | **1.529x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `587` | `syrk` | `f` | `1025x1025x1025` | 1025 | 13700183.0 | 1033 | 13536798.0 | 1.012x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `572` | `trsm` | `c` | `512x512x512` | 512 | 1943205.0 | 520 | 1879862.0 | 1.034x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `573` | `trsm` | `c` | `1023x1023x1023` | 1023 | 14049843.0 | 1031 | 13872780.0 | 1.013x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `574` | `trsm` | `c` | `1024x1024x1024` | 1024 | 13820331.0 | 1032 | 13553750.0 | 1.020x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `575` | `trsm` | `c` | `1025x1025x1025` | 1025 | 14076353.0 | 1033 | 13795932.0 | 1.020x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `568` | `trsm` | `f` | `512x512x512` | 512 | 3410354.0 | 520 | 1848232.0 | **1.845x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `569` | `trsm` | `f` | `1023x1023x1023` | 1023 | 13467652.0 | 1031 | 13297488.0 | 1.013x |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `570` | `trsm` | `f` | `1024x1024x1024` | 1024 | 19567804.0 | 1032 | 13291798.0 | **1.472x** |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `571` | `trsm` | `f` | `1025x1025x1025` | 1025 | 13884459.0 | 1033 | 13511641.0 | 1.028x |

## Grid `B2-stride-270` (32 cell jobs, 64 records)

| rev | job | host | nproc | cpus | active_MHz | primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples |
|---|---:|---|---:|---|---:|---|---|---|---|---:|---|---:|---:|---:|---:|
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `564` | `not recorded` | not recorded | `0` | 2985.38 | `gemm` | `c` | `512x512x512` | `pad-0` | 512 | `row-major-pow2` | 2946909.0 | 91.09 | 14374.0 | 86 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `564` | `not recorded` | not recorded | `0` | 2985.38 | `gemm` | `c` | `512x512x512` | `pad-8` | 520 | `row-major-padded` | 2941589.0 | 91.26 | 14894.5 | 87 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `565` | `not recorded` | not recorded | `0` | 2984.11 | `gemm` | `c` | `1023x1023x1023` | `pad-0` | 1023 | `row-major` | 23754381.0 | 90.14 | 58268.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `565` | `not recorded` | not recorded | `0` | 2984.11 | `gemm` | `c` | `1023x1023x1023` | `pad-8` | 1031 | `row-major-padded` | 23717564.0 | 90.28 | 55011.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `566` | `not recorded` | not recorded | `0` | 2985.61 | `gemm` | `c` | `1024x1024x1024` | `pad-0` | 1024 | `row-major-pow2` | 23891407.0 | 89.89 | 137680.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `566` | `not recorded` | not recorded | `0` | 2985.61 | `gemm` | `c` | `1024x1024x1024` | `pad-8` | 1032 | `row-major-padded` | 23763210.0 | 90.37 | 65628.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `567` | `not recorded` | not recorded | `0` | 2986.56 | `gemm` | `c` | `1025x1025x1025` | `pad-0` | 1025 | `row-major` | 24556105.0 | 87.71 | 87242.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `567` | `not recorded` | not recorded | `0` | 2986.56 | `gemm` | `c` | `1025x1025x1025` | `pad-8` | 1033 | `row-major-padded` | 24501418.0 | 87.90 | 101437.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `560` | `not recorded` | not recorded | `0` | 2984.56 | `gemm` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 2948009.0 | 91.06 | 7600.0 | 85 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `560` | `not recorded` | not recorded | `0` | 2984.56 | `gemm` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 2941984.5 | 91.24 | 7730.0 | 88 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `561` | `not recorded` | not recorded | `0` | 2986.89 | `gemm` | `f` | `1023x1023x1023` | `pad-0` | 1023 | `col-major` | 23812311.0 | 89.92 | 79363.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `561` | `not recorded` | not recorded | `0` | 2986.89 | `gemm` | `f` | `1023x1023x1023` | `pad-8` | 1031 | `col-major-padded` | 23727323.0 | 90.24 | 55336.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `562` | `not recorded` | not recorded | `0` | 2986.57 | `gemm` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 23912737.0 | 89.81 | 98141.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `562` | `not recorded` | not recorded | `0` | 2986.57 | `gemm` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 23777712.0 | 90.31 | 64592.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `563` | `not recorded` | not recorded | `0` | 2983.92 | `gemm` | `f` | `1025x1025x1025` | `pad-0` | 1025 | `col-major` | 24562977.0 | 87.68 | 79993.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `563` | `not recorded` | not recorded | `0` | 2983.92 | `gemm` | `f` | `1025x1025x1025` | `pad-8` | 1033 | `col-major-padded` | 24472610.0 | 88.01 | 113396.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `580` | `not recorded` | not recorded | `0` | 2984.49 | `gemmt` | `c` | `512x512x512` | `pad-0` | 512 | `row-major-pow2` | 1645939.0 | 81.70 | 5414.5 | 155 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `580` | `not recorded` | not recorded | `0` | 2984.49 | `gemmt` | `c` | `512x512x512` | `pad-8` | 520 | `row-major-padded` | 1635919.0 | 82.20 | 3230.0 | 155 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `581` | `not recorded` | not recorded | `0` | 2984.80 | `gemmt` | `c` | `1023x1023x1023` | `pad-0` | 1023 | `row-major` | 12700655.0 | 84.38 | 21549.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `581` | `not recorded` | not recorded | `0` | 2984.80 | `gemmt` | `c` | `1023x1023x1023` | `pad-8` | 1031 | `row-major-padded` | 12620646.0 | 84.91 | 12595.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `582` | `not recorded` | not recorded | `0` | 2985.12 | `gemmt` | `c` | `1024x1024x1024` | `pad-0` | 1024 | `row-major-pow2` | 12786030.0 | 84.06 | 35973.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `582` | `not recorded` | not recorded | `0` | 2985.12 | `gemmt` | `c` | `1024x1024x1024` | `pad-8` | 1032 | `row-major-padded` | 12691543.0 | 84.69 | 15329.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `583` | `not recorded` | not recorded | `0` | 2985.53 | `gemmt` | `c` | `1025x1025x1025` | `pad-0` | 1025 | `row-major` | 13028793.0 | 82.74 | 66828.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `583` | `not recorded` | not recorded | `0` | 2985.53 | `gemmt` | `c` | `1025x1025x1025` | `pad-8` | 1033 | `row-major-padded` | 12909197.0 | 83.50 | 39503.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `576` | `not recorded` | not recorded | `0` | 2985.03 | `gemmt` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 1624739.0 | 82.77 | 4650.0 | 155 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `576` | `not recorded` | not recorded | `0` | 2985.03 | `gemmt` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 1619320.0 | 83.05 | 5914.5 | 155 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `577` | `not recorded` | not recorded | `0` | 2985.39 | `gemmt` | `f` | `1023x1023x1023` | `pad-0` | 1023 | `col-major` | 12555090.0 | 85.36 | 28478.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `577` | `not recorded` | not recorded | `0` | 2985.39 | `gemmt` | `f` | `1023x1023x1023` | `pad-8` | 1031 | `col-major-padded` | 12500821.0 | 85.73 | 26884.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `578` | `not recorded` | not recorded | `0` | 2985.06 | `gemmt` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 12610428.0 | 85.23 | 73488.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `578` | `not recorded` | not recorded | `0` | 2985.06 | `gemmt` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 12540461.0 | 85.71 | 53843.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `579` | `not recorded` | not recorded | `0` | 2984.87 | `gemmt` | `f` | `1025x1025x1025` | `pad-0` | 1025 | `col-major` | 13139612.0 | 82.04 | 46414.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `579` | `not recorded` | not recorded | `0` | 2984.87 | `gemmt` | `f` | `1025x1025x1025` | `pad-8` | 1033 | `col-major-padded` | 13066674.0 | 82.50 | 33624.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `588` | `not recorded` | not recorded | `0` | 2978.92 | `syrk` | `c` | `512x512x512` | `pad-0` | 512 | `row-major-pow2` | 1707991.5 | 78.74 | 9799.2 | 150 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `588` | `not recorded` | not recorded | `0` | 2978.92 | `syrk` | `c` | `512x512x512` | `pad-8` | 520 | `row-major-padded` | 1636289.0 | 82.19 | 8585.0 | 155 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `589` | `not recorded` | not recorded | `0` | 2984.75 | `syrk` | `c` | `1023x1023x1023` | `pad-0` | 1023 | `row-major` | 12601487.0 | 85.04 | 61918.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `589` | `not recorded` | not recorded | `0` | 2984.75 | `syrk` | `c` | `1023x1023x1023` | `pad-8` | 1031 | `row-major-padded` | 12550127.0 | 85.39 | 126991.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `590` | `not recorded` | not recorded | `0` | 2985.55 | `syrk` | `c` | `1024x1024x1024` | `pad-0` | 1024 | `row-major-pow2` | 12785340.0 | 84.06 | 38954.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `590` | `not recorded` | not recorded | `0` | 2985.55 | `syrk` | `c` | `1024x1024x1024` | `pad-8` | 1032 | `row-major-padded` | 12501770.0 | 85.97 | 64542.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `591` | `not recorded` | not recorded | `0` | 2985.54 | `syrk` | `c` | `1025x1025x1025` | `pad-0` | 1025 | `row-major` | 12775861.0 | 84.37 | 26869.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `591` | `not recorded` | not recorded | `0` | 2985.54 | `syrk` | `c` | `1025x1025x1025` | `pad-8` | 1033 | `row-major-padded` | 12711643.0 | 84.80 | 15014.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `584` | `not recorded` | not recorded | `0` | 2984.39 | `syrk` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 2568500.0 | 52.36 | 42335.8 | 100 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `584` | `not recorded` | not recorded | `0` | 2984.39 | `syrk` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 1686457.0 | 79.74 | 14822.2 | 150 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `585` | `not recorded` | not recorded | `0` | 2984.42 | `syrk` | `f` | `1023x1023x1023` | `pad-0` | 1023 | `col-major` | 13006865.0 | 82.39 | 108242.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `585` | `not recorded` | not recorded | `0` | 2984.42 | `syrk` | `f` | `1023x1023x1023` | `pad-8` | 1031 | `col-major-padded` | 12876349.0 | 83.23 | 101257.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `586` | `not recorded` | not recorded | `0` | 2984.63 | `syrk` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 19653138.0 | 54.69 | 419317.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `586` | `not recorded` | not recorded | `0` | 2984.63 | `syrk` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 12852060.0 | 83.63 | 301430.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `587` | `not recorded` | not recorded | `0` | 2983.56 | `syrk` | `f` | `1025x1025x1025` | `pad-0` | 1025 | `col-major` | 13700183.0 | 78.68 | 102427.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `587` | `not recorded` | not recorded | `0` | 2983.56 | `syrk` | `f` | `1025x1025x1025` | `pad-8` | 1033 | `col-major-padded` | 13536798.0 | 79.63 | 101291.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `572` | `not recorded` | not recorded | `0` | 2983.97 | `trsm` | `c` | `512x512x512` | `pad-0` | 512 | `row-major-pow2` | 1943205.0 | 69.07 | 6011.8 | 130 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `572` | `not recorded` | not recorded | `0` | 2983.97 | `trsm` | `c` | `512x512x512` | `pad-8` | 520 | `row-major-padded` | 1879862.0 | 71.40 | 5479.0 | 135 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `573` | `not recorded` | not recorded | `0` | 2983.26 | `trsm` | `c` | `1023x1023x1023` | `pad-0` | 1023 | `row-major` | 14049843.0 | 76.20 | 220668.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `573` | `not recorded` | not recorded | `0` | 2983.26 | `trsm` | `c` | `1023x1023x1023` | `pad-8` | 1031 | `row-major-padded` | 13872780.0 | 77.17 | 143940.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `574` | `not recorded` | not recorded | `0` | 2986.83 | `trsm` | `c` | `1024x1024x1024` | `pad-0` | 1024 | `row-major-pow2` | 13820331.0 | 77.69 | 40034.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `574` | `not recorded` | not recorded | `0` | 2986.83 | `trsm` | `c` | `1024x1024x1024` | `pad-8` | 1032 | `row-major-padded` | 13553750.0 | 79.22 | 36109.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `575` | `not recorded` | not recorded | `0` | 2985.97 | `trsm` | `c` | `1025x1025x1025` | `pad-0` | 1025 | `row-major` | 14076353.0 | 76.50 | 43488.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `575` | `not recorded` | not recorded | `0` | 2985.97 | `trsm` | `c` | `1025x1025x1025` | `pad-8` | 1033 | `row-major-padded` | 13795932.0 | 78.06 | 45159.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `568` | `not recorded` | not recorded | `0` | 2983.84 | `trsm` | `f` | `512x512x512` | `pad-0` | 512 | `col-major-pow2` | 3410354.0 | 39.36 | 80168.0 | 75 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `568` | `not recorded` | not recorded | `0` | 2983.84 | `trsm` | `f` | `512x512x512` | `pad-8` | 520 | `col-major-padded` | 1848232.0 | 72.62 | 6225.5 | 139 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `569` | `not recorded` | not recorded | `0` | 2984.29 | `trsm` | `f` | `1023x1023x1023` | `pad-0` | 1023 | `col-major` | 13467652.0 | 79.49 | 59352.5 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `569` | `not recorded` | not recorded | `0` | 2984.29 | `trsm` | `f` | `1023x1023x1023` | `pad-8` | 1031 | `col-major-padded` | 13297488.0 | 80.51 | 55853.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `570` | `not recorded` | not recorded | `0` | 2986.51 | `trsm` | `f` | `1024x1024x1024` | `pad-0` | 1024 | `col-major-pow2` | 19567804.0 | 54.87 | 187304.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `570` | `not recorded` | not recorded | `0` | 2986.51 | `trsm` | `f` | `1024x1024x1024` | `pad-8` | 1032 | `col-major-padded` | 13291798.0 | 80.78 | 48758.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `571` | `not recorded` | not recorded | `0` | 2983.15 | `trsm` | `f` | `1025x1025x1025` | `pad-0` | 1025 | `col-major` | 13884459.0 | 77.56 | 128950.0 | 55 |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | `571` | `not recorded` | not recorded | `0` | 2983.15 | `trsm` | `f` | `1025x1025x1025` | `pad-8` | 1033 | `col-major-padded` | 13511641.0 | 79.70 | 86448.0 | 55 |

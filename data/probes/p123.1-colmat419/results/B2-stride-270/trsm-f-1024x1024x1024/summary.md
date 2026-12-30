# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2994051 kHz` (mean peak `2994.81 MHz`, `freq_active_core_ok=True`, temp max `44.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm | f | 1024x1024x1024 | pad-0 | 1024 | col-major-pow2 | 14030567.0 | 76.53 | 55869.5 | 55 | 2994.8 |
| trsm | f | 1024x1024x1024 | pad-8 | 1032 | col-major-padded | 13333048.0 | 80.53 | 49708.0 | 55 | 2994.8 |

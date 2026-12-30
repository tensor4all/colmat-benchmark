# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2992238 kHz` (mean peak `2993.36 MHz`, `freq_active_core_ok=True`, temp max `42.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm | c | 1024x1024x1024 | pad-0 | 1024 | row-major-pow2 | 13777954.0 | 77.93 | 73928.5 | 55 | 2993.4 |
| trsm | c | 1024x1024x1024 | pad-8 | 1032 | row-major-padded | 13476183.0 | 79.68 | 29598.5 | 55 | 2993.4 |

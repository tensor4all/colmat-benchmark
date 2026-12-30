# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2992456 kHz` (mean peak `2993.25 MHz`, `freq_active_core_ok=True`, temp max `41.0 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| syrk | f | 1024x1024x1024 | pad-0 | 1024 | col-major-pow2 | 19813320.0 | 54.25 | 82962.0 | 55 | 2993.2 |
| syrk | f | 1024x1024x1024 | pad-8 | 1032 | col-major-padded | 13062895.0 | 82.28 | 170894.0 | 55 | 2993.2 |

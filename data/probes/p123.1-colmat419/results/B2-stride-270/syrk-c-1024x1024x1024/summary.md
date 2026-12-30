# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2988483 kHz` (mean peak `2990.37 MHz`, `freq_active_core_ok=True`, temp max `40.0 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| syrk | c | 1024x1024x1024 | pad-0 | 1024 | row-major-pow2 | 12830682.0 | 83.77 | 37022.5 | 55 | 2990.4 |
| syrk | c | 1024x1024x1024 | pad-8 | 1032 | row-major-padded | 12499808.0 | 85.98 | 20691.5 | 55 | 2990.4 |

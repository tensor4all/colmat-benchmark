# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2992763 kHz` (mean peak `2993.91 MHz`, `freq_active_core_ok=True`, temp max `43.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm | c | 512x512x512 | pad-0 | 512 | row-major-pow2 | 1936708.5 | 69.30 | 8569.2 | 130 | 2993.9 |
| trsm | c | 512x512x512 | pad-8 | 520 | row-major-padded | 1873960.0 | 71.62 | 5765.0 | 135 | 2993.9 |

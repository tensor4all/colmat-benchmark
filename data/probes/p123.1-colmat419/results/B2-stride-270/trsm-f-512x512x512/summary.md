# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2978613 kHz` (mean peak `2983.31 MHz`, `freq_active_core_ok=True`, temp max `46.0 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm | f | 512x512x512 | pad-0 | 512 | col-major-pow2 | 2030836.0 | 66.09 | 22069.0 | 125 | 2983.3 |
| trsm | f | 512x512x512 | pad-8 | 520 | col-major-padded | 1851772.0 | 72.48 | 15029.0 | 137 | 2983.3 |

# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2993479 kHz` (mean peak `2994.13 MHz`, `freq_active_core_ok=True`, temp max `42.0 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| syrk | f | 512x512x512 | pad-0 | 512 | col-major-pow2 | 2578033.5 | 52.16 | 9869.2 | 100 | 2994.1 |
| syrk | f | 512x512x512 | pad-8 | 520 | col-major-padded | 1701415.5 | 79.04 | 21932.0 | 150 | 2994.1 |

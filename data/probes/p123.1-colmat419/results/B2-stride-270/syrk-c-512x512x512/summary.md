# B2-stride-270 summary (Slurm job `10063`)

- Active-core peak freq min: `2987565 kHz` (mean peak `2988.88 MHz`, `freq_active_core_ok=True`, temp max `40.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| syrk | c | 512x512x512 | pad-0 | 512 | row-major-pow2 | 1711795.5 | 78.56 | 7760.0 | 150 | 2988.9 |
| syrk | c | 512x512x512 | pad-8 | 520 | row-major-padded | 1637038.0 | 82.15 | 5399.5 | 155 | 2988.9 |

# B2-trsm-upanel-234 summary (Slurm job `10063`)

- Active-core peak freq min: `2983771 kHz` (mean peak `2984.76 MHz`, `freq_active_core_ok=True`, temp max `47.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm_unit_lower | c | 16x16x16 | ld-1023 | 1023 | row-major-padded | 350.0 | 11.70 | 20.0 | 1005 | 2984.8 |
| trsm_unit_lower | c | 16x16x16 | ld-1024 | 1024 | row-major-padded | 430.0 | 9.53 | 80.0 | 1005 | 2984.8 |
| trsm_unit_lower | c | 16x16x16 | ld-1025 | 1025 | row-major-padded | 370.0 | 11.07 | 30.0 | 1005 | 2984.8 |
| trsm_unit_lower | c | 16x16x16 | ld-1032 | 1032 | row-major-padded | 320.0 | 12.80 | 10.0 | 1005 | 2984.8 |
| trsm_unit_lower | c | 16x16x16 | ld-512 | 512 | row-major-padded | 420.0 | 9.75 | 30.0 | 1005 | 2984.8 |
| trsm_unit_lower | c | 16x16x16 | ld-520 | 520 | row-major-padded | 320.0 | 12.80 | 10.0 | 1005 | 2984.8 |

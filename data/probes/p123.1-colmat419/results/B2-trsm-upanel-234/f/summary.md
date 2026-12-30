# B2-trsm-upanel-234 summary (Slurm job `10063`)

- Active-core peak freq min: `2981539 kHz` (mean peak `2983.24 MHz`, `freq_active_core_ok=True`, temp max `49.5 C`)

| primitive | order | shape | candidate | ld | layout_class | median_ns | GFLOP/s | iqr_ns | samples | peak_MHz |
|---|---|---|---|---:|---|---:|---:|---:|---:|---:|
| trsm_unit_lower | f | 16x16x16 | ld-1023 | 1023 | col-major-padded | 380.0 | 10.78 | 20.0 | 1005 | 2983.2 |
| trsm_unit_lower | f | 16x16x16 | ld-1024 | 1024 | col-major-padded | 550.0 | 7.45 | 30.0 | 1005 | 2983.2 |
| trsm_unit_lower | f | 16x16x16 | ld-1025 | 1025 | col-major-padded | 430.0 | 9.53 | 40.0 | 1005 | 2983.2 |
| trsm_unit_lower | f | 16x16x16 | ld-1032 | 1032 | col-major-padded | 350.0 | 11.70 | 10.0 | 1005 | 2983.2 |
| trsm_unit_lower | f | 16x16x16 | ld-512 | 512 | col-major-padded | 560.0 | 7.31 | 30.0 | 1005 | 2983.2 |
| trsm_unit_lower | f | 16x16x16 | ld-520 | 520 | col-major-padded | 350.0 | 11.70 | 10.0 | 1005 | 2983.2 |

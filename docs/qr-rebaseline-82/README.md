# `qr-rebaseline-82` Measurement (`tensor4all/colmat-rs#82`)

- Measured `colmat-rs` full SHA: `e54107a19fd79b6852746f2c92adef765d2fb941`
- Profile: `evo2-zen5-16c-smt-off` (`evo2` / `EVO-X2`, SMT off, boost=0, governor=performance, 3.0 GHz cap)
- Grid: `4096x256`, `f64`, column-major `f`, threads `1 / 4 / 8`, MKL arm (`colmat`, `faer`, `lapack-mkl`), families `qr_factor` and `qr`
- Frozen protocol: `--prime-ms 250 --reps 5 --aa 3 --statistic median`, `PINNED_RETRIES=8`, 20 ms active-window `FreqSampler` (`freq_threshold_khz=2850000`, idle `2000000` kHz excluded from active verdict)

| colmat_sha | job_id | host | nproc | family | T | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | MHz (min/med/max) | threshold (kHz) | active/idle | guard |
|---|---:|---|---:|---|---:|---:|---:|---:|---:|---|---:|---|---|
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1359` | `EVO-X2` | `16` | `qr_factor` | 1 | `10.287783` | `11.092848` | `18.532182` | `0.5551` | `2972.703` / `2983.200` / `2993.567` | `2850000` | `652/0` | PASS |
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1359` | `EVO-X2` | `16` | `qr` | 1 | `24.583369` | `23.907102` | `49.071452` | `0.5010` | `2972.703` / `2983.200` / `2993.567` | `2850000` | `652/0` | PASS |
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1360` | `EVO-X2` | `16` | `qr_factor` | 4 | `4.818497` | `8.220089` | `6.694937` | `0.7197` | `2936.382` / `2971.702` / `3003.447` | `2850000` | `1835/5` | PASS |
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1360` | `EVO-X2` | `16` | `qr` | 4 | `8.850039` | `11.886223` | `15.298585` | `0.5785` | `2936.382` / `2971.702` / `3003.447` | `2850000` | `1835/5` | PASS |
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1361` | `EVO-X2` | `16` | `qr_factor` | 8 | `3.952255` | `9.209447` | `3.796699` | `1.0410` | `2882.331` / `2979.211` / `3022.008` | `2850000` | `3383/17` | PASS |
| `e54107a19fd79b6852746f2c92adef765d2fb941` | `1361` | `EVO-X2` | `16` | `qr` | 8 | `6.369488` | `13.214190` | `9.356763` | `0.6807` | `2882.331` / `2979.211` / `3022.008` | `2850000` | `3383/17` | PASS |


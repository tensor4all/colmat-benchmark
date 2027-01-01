# p324.3 colmat-rs#82 qr_factor evo2 rows

Measured: `colmat-rs` `1e5771e63b0e86a581743ff19c12836ff6454781` against MKL 2026.2,
`qr_factor` `4096x256` `f64` F order, 1T / 4T / 8T, host `EVO-X2` (`nproc=16`), profile
`evo2-zen5-16c-smt-off`.

Values are milliseconds, median of the 6 recorded process medians per engine (`--aa 6`,
each process median over `--reps 5` after `--prime-ms 250`).

| threads | measured CPUs | colmat (ms) | lapack-mkl (ms) | colmat/MKL | MHz median | job |
|---:|---|---:|---:|---:|---:|---:|
| 1 | 0 | 10.270727 | 18.673485 | 0.5500 | 2968.1 | 10675 |
| 4 | 0-3 | 4.818140 | 6.704137 | 0.7187 | 2970.9 | 10675 |
| 8 | 0-7 | 3.928018 | 3.818782 | 1.0286 | 2976.4 | 10675 |

Minimum sampled MHz across the run: 2956.4 MHz (floor 2850.0 MHz).

Decision rule for `tensor4all/colmat-rs#82`: if 8T `colmat/MKL <= 1.00` with no regression
at 1T/4T, the issue closes with the table; otherwise the numbers go to the owner. 8T is
`1.0286 > 1.00` (no 1T/4T regression), so `#82` stays open and the numbers go to the owner.

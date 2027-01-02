# p454.7: colmat-rs#530 tridiagonal reduction and eigenvalues (keyaki)

Before = `1e5771e63b0e86a581743ff19c12836ff6454781` (merge-base of colmat-rs `main` and PR #530).
After  = `a5a58fdc059143cc5fc64716150ed733facbaa65` (PR #530 head named by the owner order).

Not covered: the colmat-rs#530 PR head has since advanced to `b9e01e0ddd39f78ff1c6b532e1184f7b947d0533`, which was not measured here. Upstream faer is not linked: this probe compares colmat BEFORE vs AFTER directly.

## Probe

`harness/common.rs` (built into standalone binaries `bench-before` and `bench-after` with `rustc 1.100.0 (0ef1bc386 2026-11-09)`) times three operations on a deterministic Hermitian matrix of size `n x n`:

- `tridiag`: `linalg::evd::tridiag::tridiag_in_place` with `recommended_block_size`, input restored outside the clock;
- `eigh_full`: `linalg::evd::self_adjoint_evd` with `ComputeEigenvectors::Yes`;
- `eigh_vals`: `linalg::evd::self_adjoint_evd` with `ComputeEigenvectors::No`.

Residuals are checked and recorded per row (probe matrix `X` with 4 columns, `eps = f64::EPSILON`, limit `100.0`):

- `tridiag`: `||A X - Q T Q^H X||_inf / (n ||A||_inf ||X||_inf eps)` (`ax_minus_qtqhx_inf`) and `||Q (Q^H X) - X||_inf / (n ||X||_inf eps)` (`qqhx_minus_x_inf`);
- `eigh_full`: `||A (U X) - U (S X)||_inf / (n ||A||_inf ||X||_inf eps)` (`aux_minus_usx_inf`) and `||U^H (U X) - X||_inf / (n ||X||_inf eps)` (`uhux_minus_x_inf`);
- `eigh_vals`: `max_i |s_vals[i] - s_full[i]| / (n ||A||_inf eps)` (`vals_vs_full_max`) and `|sum(s_vals) - tr(A)| / (n ||A||_inf eps)` (`trace_residual`).

Cells: `op` in `{tridiag, eigh_vals, eigh_full}` x `dtype` in `{f64, c64}` x `n` in `{64, 128, 256, 512, 1024, 2048, 4096}` x `threads` in `{8, 32, 60}` = 126 `(op, dtype, n, T)` cells (42 `(dtype, n, T)` invocations).
Each invocation runs ABBA (`before A1, after B1, after B2, before A2`), short-first phases with `n=4096` at 60T, 32T, 8T last. Ambient `RAYON_NUM_THREADS`, `OMP_NUM_THREADS`, `OPENBLAS_NUM_THREADS`, and `MKL_NUM_THREADS` are stripped so `colmat::team::with_team(threads, ...)` controls thread count explicitly.

## Job and Host

- Slurm job `19117` on `keyaki` (`lab-job`, 60 CPUs, `-t 60`, started `2027-01-02T13:57:59+09:00`, finished `2027-01-02T14:17:58+09:00`): **COMPLETED, status 0** (build ~4 min, 42 cells in 16.00 min, 0 missing cells).
- Host: `keyaki` — AMD EPYC 7702P 64-Core Processor, 1 socket, 1 NUMA node, 64 online CPUs (`0-63`, SMT off), 256 MiB L3.
- Allocation: `cpus_allowed = 0-59` on all 504 raw records.
- Power: `boost = 0`, `governor = performance`, THP `always [madvise] never` on startup and on all 504 raw records.
- Clock sampler (`scaling_cur_freq` across all 64 CPUs, sampled immediately after each subprocess exits):
  - `T=8`: `freq_med` = `2000.0 MHz` (168/168), `freq_min` `1594.4–1892.4 MHz`, `freq_max` `2000.0–2005.3 MHz`.
  - `T=32`: `freq_med` = `1998.8–2000.0 MHz` (159/168 at `2000.0`), `freq_min` `1595.2–1992.6 MHz`, `freq_max` `2000.0–2005.6 MHz`.
  - `T=60`: `freq_med` = `1996.3–2000.0 MHz` (48/168 at `2000.0`, 120/168 live APERF/MPERF readings `1996.3–1999.9 MHz`), `freq_min` `1579.9–1991.5 MHz`, `freq_max` `2000.0–2006.3 MHz`.
  - Note: `freq_med = 2000.0 MHz` is not a stuck fake value — at 60T most cores were just active and report live APERF/MPERF frequencies (`1996.3–2006.3 MHz`) around the 2.0 GHz non-boost base clock, while at 8T/32T more than half the 64 CPUs are idle post-exit and report the nominal `2000.0 MHz` P0 frequency (with idle-transition dips on individual cores down to `~1.58–1.80 GHz`).
- Logs: sanitized copies in [logs/19117.lab-job.log](logs/19117.lab-job.log) and [logs/lab.log](logs/lab.log).

## Results

Harvest: `python3 harvest.py .` produced [results/summary.json](results/summary.json) (126 cells, 0 missing) and [results/summary.tsv](results/summary.tsv) from [results/raw_rows.jsonl](results/raw_rows.jsonl) / [results/raw_rows.tsv](results/raw_rows.tsv) (504 raw records).

### Key `n=4096` rows (`tridiag c64 60T` first)

| op | dtype | n | T | before med (µs) | after med (µs) | after/before | delta % | before/after n_rep | before max res | after max res |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | --- | ---: | ---: |
| **tridiag** | **c64** | **4096** | **60** | **1777915.0** | **1542259.6** | **0.8675x** | **-13.26%** | 4/4 | 9.350e-05 | 9.878e-05 |
| tridiag | c64 | 4096 | 32 | 2243431.8 | 2179067.6 | 0.9713x | -2.87% | 4/4 | 1.028e-04 | 9.575e-05 |
| tridiag | c64 | 4096 | 8 | 7979728.6 | 7961074.8 | 0.9977x | -0.23% | 4/4 | 1.005e-04 | 9.912e-05 |
| tridiag | f64 | 4096 | 60 | 821134.5 | 804556.0 | 0.9798x | -2.02% | 4/4 | 8.808e-05 | 7.777e-05 |
| tridiag | f64 | 4096 | 32 | 814429.8 | 786278.6 | 0.9654x | -3.46% | 4/4 | 8.375e-05 | 8.210e-05 |
| tridiag | f64 | 4096 | 8 | 3219938.0 | 3223613.5 | 1.0011x | +0.11% | 4/4 | 8.265e-05 | 7.934e-05 |
| eigh_vals | c64 | 4096 | 60 | 1858065.4 | 1612399.9 | 0.8678x | -13.22% | 4/4 | 9.259e-04 | 9.259e-04 |
| eigh_vals | c64 | 4096 | 32 | 2157801.0 | 2077855.5 | 0.9629x | -3.71% | 4/4 | 9.971e-04 | 9.971e-04 |
| eigh_vals | c64 | 4096 | 8 | 8379764.5 | 8386821.6 | 1.0008x | +0.08% | 4/4 | 1.075e-03 | 1.075e-03 |
| eigh_vals | f64 | 4096 | 60 | 1144691.1 | 1124247.1 | 0.9821x | -1.79% | 4/4 | 1.253e-03 | 1.253e-03 |
| eigh_vals | f64 | 4096 | 32 | 1168374.4 | 1142711.0 | 0.9780x | -2.20% | 4/4 | 1.132e-03 | 1.132e-03 |
| eigh_vals | f64 | 4096 | 8 | 3592094.7 | 3583391.7 | 0.9976x | -0.24% | 4/4 | 1.170e-03 | 1.170e-03 |
| eigh_full | c64 | 4096 | 60 | 2030831.7 | 1814254.3 | 0.8934x | -10.66% | 4/4 | 1.116e-04 | 1.088e-04 |
| eigh_full | c64 | 4096 | 32 | 2688157.3 | 2614255.7 | 0.9725x | -2.75% | 4/4 | 1.165e-04 | 1.217e-04 |
| eigh_full | c64 | 4096 | 8 | 11244400.7 | 11228473.5 | 0.9986x | -0.14% | 4/4 | 1.258e-04 | 1.251e-04 |
| eigh_full | f64 | 4096 | 60 | 993968.1 | 977462.5 | 0.9834x | -1.66% | 4/4 | 1.066e-04 | 1.064e-04 |
| eigh_full | f64 | 4096 | 32 | 1119684.9 | 1104393.5 | 0.9863x | -1.37% | 4/4 | 1.014e-04 | 1.101e-04 |
| eigh_full | f64 | 4096 | 8 | 4384377.7 | 4393964.9 | 1.0022x | +0.22% | 4/4 | 1.067e-04 | 1.083e-04 |

ABBA round medians for `n=4096 c64 60T`:
- `tridiag`: A1 = 1758.6 ms, B1 = 1564.3 ms, B2 = 1520.1 ms, A2 = 1816.1 ms (consistent gain in both rounds).
- `eigh_vals`: A1 = 1894.7 ms, B1 = 1613.8 ms, B2 = 1612.2 ms, A2 = 1802.5 ms.
- `eigh_full`: A1 = 2017.1 ms, B1 = 1816.6 ms, B2 = 1812.5 ms, A2 = 2041.7 ms.

### `after/before` median ratio across all 126 cells (`< 1` means after is faster)

#### tridiag c64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 1.0002 | 1.0005 | 0.9965 |
| 128 | 0.9984 | 1.0005 | 0.9980 |
| 256 | 0.9870 | 0.9950 | 0.9881 |
| 512 | 0.9156 | 0.9920 | 0.9897 |
| 1024 | 1.0037 | 0.9674 | 0.9498 |
| 2048 | 0.9604 | 1.0214 | 1.0136 |
| 4096 | 0.9977 | 0.9713 | 0.8675 |

#### tridiag f64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 1.0162 | 1.0164 | 1.0225 |
| 128 | 1.0196 | 1.0075 | 1.0204 |
| 256 | 1.0033 | 0.9909 | 1.0152 |
| 512 | 0.9871 | 0.9813 | 0.9688 |
| 1024 | 0.8115 | 0.9732 | 0.9823 |
| 2048 | 0.9989 | 0.9967 | 0.9573 |
| 4096 | 1.0011 | 0.9654 | 0.9798 |

#### eigh_vals c64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 0.9990 | 1.0003 | 0.9991 |
| 128 | 0.9993 | 0.9985 | 0.9981 |
| 256 | 0.9973 | 0.9986 | 1.0031 |
| 512 | 0.9904 | 0.9963 | 0.9955 |
| 1024 | 0.9932 | 0.9814 | 0.9825 |
| 2048 | 0.9974 | 0.9737 | 0.9722 |
| 4096 | 1.0008 | 0.9629 | 0.8678 |

#### eigh_vals f64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 1.0114 | 1.0085 | 1.0148 |
| 128 | 1.0071 | 1.0005 | 1.0100 |
| 256 | 1.0018 | 0.9982 | 1.0082 |
| 512 | 0.9930 | 0.9832 | 0.9725 |
| 1024 | 0.9880 | 0.9863 | 0.9925 |
| 2048 | 0.9947 | 0.9922 | 0.9976 |
| 4096 | 0.9976 | 0.9780 | 0.9821 |

#### eigh_full c64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 1.0037 | 1.0058 | 0.9977 |
| 128 | 0.9965 | 1.0011 | 0.9977 |
| 256 | 0.9926 | 0.9981 | 0.9949 |
| 512 | 0.9904 | 0.9956 | 0.9935 |
| 1024 | 1.0005 | 1.0098 | 0.9865 |
| 2048 | 0.9960 | 0.9765 | 0.9799 |
| 4096 | 0.9986 | 0.9725 | 0.8934 |

#### eigh_full f64

| n | 8T | 32T | 60T |
| ---: | ---: | ---: | ---: |
| 64 | 1.0143 | 1.0034 | 1.0175 |
| 128 | 1.0069 | 1.0005 | 1.0087 |
| 256 | 1.0104 | 0.9900 | 1.0039 |
| 512 | 0.9820 | 0.9837 | 0.9751 |
| 1024 | 0.9797 | 0.9760 | 0.9883 |
| 2048 | 0.9963 | 0.9923 | 1.0000 |
| 4096 | 1.0022 | 0.9863 | 0.9834 |

### Regressions (`> 3%` slower) and large gains (`>= 3%` faster)

- **Cells > 3% slower:** **0 / 126** (largest slowdown across the entire grid is `+2.25%` at `tridiag f64 n=64 60T`, `153.1 -> 156.6 µs`, and `+2.14%` at `tridiag c64 n=2048 32T`).
- **Cells >= 3% faster (12 / 126):**
  - `tridiag f64 n=1024 8T`: `0.8115x` (`-18.85%`, `53519.6 -> 43429.3 µs`; ABBA A1=53874, B1=43785, B2=43168, A2=53377 µs)
  - `tridiag c64 n=4096 60T`: `0.8675x` (`-13.26%`, `1777915.0 -> 1542259.6 µs`)
  - `eigh_vals c64 n=4096 60T`: `0.8678x` (`-13.22%`, `1858065.4 -> 1612399.9 µs`)
  - `eigh_full c64 n=4096 60T`: `0.8934x` (`-10.66%`, `2030831.7 -> 1814254.3 µs`)
  - `tridiag c64 n=512 8T`: `0.9156x` (`-8.45%`, `19350.4 -> 17716.3 µs`; ABBA A1=19148, B1=17793, B2=17639, A2=19627 µs)
  - `tridiag c64 n=1024 60T`: `0.9498x` (`-5.02%`, `71333.1 -> 67750.6 µs`)
  - `tridiag f64 n=2048 60T`: `0.9573x` (`-4.28%`, `177033.8 -> 169466.3 µs`)
  - `tridiag c64 n=2048 8T`: `0.9604x` (`-3.96%`, `650502.4 -> 624767.8 µs`)
  - `eigh_vals c64 n=4096 32T`: `0.9629x` (`-3.71%`, `2157801.0 -> 2077855.5 µs`)
  - `tridiag f64 n=4096 32T`: `0.9654x` (`-3.46%`, `814429.8 -> 786278.6 µs`)
  - `tridiag c64 n=1024 32T`: `0.9674x` (`-3.26%`, `68031.3 -> 65815.0 µs`)
  - `tridiag f64 n=512 60T`: `0.9688x` (`-3.12%`, `11549.5 -> 11188.9 µs`)

### Residuals max per op

All 504 records have finite residuals far below `1.0` (matching BEFORE vs AFTER to within numerical noise):

| op | primary kind | before max | after max | aux kind | before aux max | after aux max |
| --- | --- | ---: | ---: | --- | ---: | ---: |
| `tridiag` | `ax_minus_qtqhx_inf` | `1.041e-02` | `1.041e-02` | `qqhx_minus_x_inf` | `6.559e-02` | `6.559e-02` |
| `eigh_vals` | `vals_vs_full_max` | `3.379e-02` | `3.379e-02` | `trace_residual` | `1.183e-01` | `1.183e-01` |
| `eigh_full` | `aux_minus_usx_inf` | `1.814e-02` | `1.814e-02` | `uhux_minus_x_inf` | `1.908e-01` | `1.908e-01` |

## Commands

```sh
lab-job -w keyaki -t 60 "$LOCAL_JOBDIR" -- ./run.sh
python3 harvest.py .
```

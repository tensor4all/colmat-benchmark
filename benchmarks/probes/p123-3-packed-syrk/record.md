# p123.3 evo2 packed-SYRK record

**Conclusion:** Packed was 1.34–1.69× slower than generic across all 12 cells; production tracked generic.

EVO-X2, zen5-16c, exclusive perf allocation; harness `00699a983f5138255ee940d6221a73fdc804e853`, colmat `3fff0bda064557466ca8e38bf901a6806bb5a54a`. Same binary for all routes; no external vendor or upstream comparison. f64 column-major, 15 reps, 3 warmups.

12/12 scheduler dry runs passed before submission. All jobs used `--time=00:15:00`, allowing for a cold release build, idle gate, correctness checks and the timing pass. All completed with performance governor and boost off before and after. The allocation-wide idle gate watches 0–15; the timing guard checks the listed CPU set (SMT off). Job 319 route attempt 1 was discarded for post-run load on CPU 8; only attempt 2, accepted by the staged wrapper, is listed. The 00:01:15 Slurm elapsed for job 319 includes discarded attempt 1.

Evidence is in `cells/<job-id>/` (see [manifest](manifest.md)); the source is `~/work/colmat-p123-3-2026-12-18/out/<job-id>/` on evo2. The in-repo subset omits build logs, duplicate JSON exports, and the rejected attempt’s separate archive; the route log preserves its rejection. Guard logs use `~/` for the home path.

Timing CPU sets are **declared** by the harness’s `evo2-zen5-16c-smt-off` profile (1T: CPU 8; 4T: CPUs 0–3), not chosen by Slurm. Each set stays within one L3 domain. Slurm allocated CPUs 0–15.

**Samples (total/active/idle):** total counts timing windows; active and idle count per-CPU samples summed over the watched set. Thus active + idle = 4 × total for 4T.

| Job | n | bs | T | Declared CPUs | Elapsed | MHz min / median / max | Samples (total/active/idle) | Frequency verdict |
|---|---:|---:|---:|---|---|---|---|---|
| 319 | 512 | 32 | 1 | 8 | 00:01:15 | 2972.395 / 2973.438 / 2974.481 | 3/2/1 | PASS |
| 320 | 512 | 32 | 4 | 0-3 | 00:00:19 | 2953.202 / 2953.643 / 2956.769 | 1/4/0 | PASS |
| 321 | 512 | 64 | 1 | 8 | 00:01:03 | 2974.426 / 2979.571 / 2984.716 | 2/2/0 | PASS |
| 322 | 512 | 64 | 4 | 0-3 | 00:00:19 | 2948.198 / 2948.200 / 2948.204 | 1/4/0 | PASS |
| 323 | 1024 | 32 | 1 | 8 | 00:00:21 | 2970.952 / 2976.299 / 2984.283 | 20/20/0 | PASS |
| 324 | 1024 | 32 | 4 | 0-3 | 00:00:20 | 2941.333 / 2968.238 / 2978.167 | 9/24/12 | PASS |
| 325 | 1024 | 64 | 1 | 8 | 00:00:31 | 2971.071 / 2977.249 / 2986.926 | 18/18/0 | PASS |
| 326 | 1024 | 64 | 4 | 0-3 | 00:00:20 | 2950.700 / 2973.321 / 2991.538 | 9/27/9 | PASS |
| 327 | 2048 | 32 | 1 | 8 | 00:00:27 | 2969.327 / 2979.163 / 2986.492 | 158/158/0 | PASS |
| 328 | 2048 | 32 | 4 | 0-3 | 00:00:23 | 2950.473 / 2974.502 / 3002.459 | 71/179/105 | PASS |
| 329 | 2048 | 64 | 1 | 8 | 00:00:27 | 2968.325 / 2980.379 / 2992.568 | 149/149/0 | PASS |
| 330 | 2048 | 64 | 4 | 0-3 | 00:00:56 | 2952.495 / 2975.015 / 3001.546 | 69/177/99 | PASS |

Missing cells: **0/12**. All timing windows passed the 2850 MHz gate using `scaling_cur_freq` (not APERF/MPERF). Frequency samples apply to the shared window, not to individual routes.

Each route column gives median seconds / GFLOP/s. Ratio is packed time divided by generic time (lower is faster).

## Update

Update GFLOP/s uses `Σ_j m_j*(m_j+1)*bs` FLOPs, where `m_j = n - j*bs` is the trailing dimension after block step `j` (counted from 1).
At each step the rank-`bs` SYRK updates one triangle of the `m_j × m_j` trailing block, including its diagonal. Counting a multiply and an add per rank term gives `2*bs` FLOPs per entry, so the diagonal contributes the extra `m_j*bs` beyond `m_j^2*bs`.

| Job | Generic | Packed | Production | Packed / generic |
|---|---|---|---|---:|
| 319 | 0.0006738 / 60.49 | 0.0010692 / 38.12 | 0.0006736 / 60.50 | 1.5869 |
| 320 | 0.0002000 / 203.81 | 0.0003198 / 127.43 | 0.0001996 / 204.21 | 1.5994 |
| 321 | 0.0005645 / 65.22 | 0.0009424 / 39.07 | 0.0005643 / 65.24 | 1.6694 |
| 322 | 0.0001672 / 220.14 | 0.0002788 / 132.04 | 0.0001673 / 220.11 | 1.6672 |
| 323 | 0.0053495 / 63.90 | 0.0083837 / 40.77 | 0.0053543 / 63.84 | 1.5672 |
| 324 | 0.0014745 / 231.82 | 0.0023005 / 148.58 | 0.0014740 / 231.89 | 1.5602 |
| 325 | 0.0045626 / 71.35 | 0.0077288 / 42.12 | 0.0045635 / 71.34 | 1.6940 |
| 326 | 0.0013269 / 245.34 | 0.0021875 / 148.82 | 0.0013260 / 245.52 | 1.6485 |
| 327 | 0.0443707 / 63.07 | 0.0669973 / 41.77 | 0.0442099 / 63.30 | 1.5099 |
| 328 | 0.0119977 / 233.26 | 0.0177952 / 157.27 | 0.0119034 / 235.11 | 1.4832 |
| 329 | 0.0399383 / 68.42 | 0.0636683 / 42.92 | 0.0397951 / 68.66 | 1.5942 |
| 330 | 0.0108759 / 251.25 | 0.0169909 / 160.82 | 0.0108558 / 251.71 | 1.5623 |

## Factor

| Job | Generic | Packed | Production | Packed / generic |
|---|---|---|---|---:|
| 319 | 0.0008483 / 52.74 | 0.0012366 / 36.18 | 0.0008483 / 52.74 | 1.4577 |
| 320 | 0.0003199 / 139.86 | 0.0004360 / 102.62 | 0.0003219 / 138.97 | 1.3630 |
| 321 | 0.0007966 / 56.17 | 0.0011696 / 38.25 | 0.0007955 / 56.24 | 1.4683 |
| 322 | 0.0003141 / 142.43 | 0.0004202 / 106.47 | 0.0003119 / 143.45 | 1.3377 |
| 323 | 0.0060061 / 59.59 | 0.0090372 / 39.60 | 0.0060069 / 59.58 | 1.5047 |
| 324 | 0.0018178 / 196.90 | 0.0026379 / 135.68 | 0.0018187 / 196.80 | 1.4512 |
| 325 | 0.0054546 / 65.62 | 0.0085837 / 41.70 | 0.0054546 / 65.62 | 1.5736 |
| 326 | 0.0016703 / 214.28 | 0.0025257 / 141.71 | 0.0016719 / 214.08 | 1.5121 |
| 327 | 0.0458151 / 62.50 | 0.0686454 / 41.71 | 0.0455111 / 62.91 | 1.4983 |
| 328 | 0.0125302 / 228.51 | 0.0183533 / 156.01 | 0.0124210 / 230.52 | 1.4647 |
| 329 | 0.0425749 / 67.25 | 0.0663343 / 43.16 | 0.0423835 / 67.56 | 1.5581 |
| 330 | 0.0119228 / 240.15 | 0.0178701 / 160.23 | 0.0117638 / 243.40 | 1.4988 |

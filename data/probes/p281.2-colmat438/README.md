`6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` — colmat-rs main pin for p281.2 (colmat-rs#438 certified x86-64 timing set).

> **PIN WARNING:** A row at colmat-rs#472 / 67eb1322 measures the bisected regression, not the gate.

## Provenance

- colmat-rs pin: `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` (main HEAD when the measurement started; contains #478 `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, #483 `11cdddaf3fe40e9a0254de636c55d727984049c0`, #482 `d2053f327476117420e41c1a97989ec41ed03acb`).
- Branch contains `origin/main` at `f5aff14df471358aa676aed645f94c5ae1280751` (branch base; no merge conflict with `main`).
- Kernel crates are the exact versions in the colmat-rs Cargo.lock at that pin: `nano-gemm = 0.2.2`, `t4a-private-gemm-x86 = 0.1.33` (the probe pins both exactly; `p281-probe/Cargo.lock` is committed).
- Host / profile: `EVO-X2` (`EVO-X2`, AMD Ryzen AI MAX+ 395, x86-64 AVX-512, 16 logical CPUs, SMT off, boost=0, governor=performance, `scaling_max_freq=3000000` kHz).
- Measurement date: 2026-12-26 (UTC), evo2 Slurm partition `perf`.

## Method

- `nano_gemm::planless` and the general kernel (`private_gemm_x86::gemm`, runtime AVX-512) were timed separately on the same column-major operands, 1 thread, best-of-9 timed loops, reported as `ns/row = ns/call / m`.
- Cells: `(dtype, k, n)` with `dtype in {f64, c64}`, `k, n in 2..=4` (18 cells). Each cell measures `m in {64, 128, 256, 257, 341, 342, 455, 456, 512, 513, 682, 683, 1024, 1025, 1638, 4096}` (16 rows per cell, 288 rows total). The grid contains both sides of the `m*n*k <= 16^3` gate for every `(k, n)` pair.
- One cell = one `sbatch --exclusive` `perf` job. The pilot cell (`f64-k2n2`) ran first; the remaining 17 jobs were submitted only after the pilot's frequency guard passed, chained linearly with `afterany` (never `afterok`).
- In-cell frequency samples: the existing `FreqSampler` (`scripts/p100/measure.py`) sampled measured CPU 0 while the probe ran; on evo2 `/dev/cpu/*/msr` is not readable so the source is `scaling_cur_freq`, with idle `2,000,000` kHz samples excluded and never used as the MHz median. Observer CPUs 8-15. Guard floor 2,850,000 kHz; every cell PASSED.
- Every row carries the full 40-hex colmat pin as its first column; the 288 rows are in `rows.tsv`.

## Per-cell job ids and frequency guard

| colmat_sha | cell | dtype | k | n | sbatch job | host | nproc | threads | MHz min / median / max | freq source | active / idle samples | guard |
|---|---|---|---:|---:|---:|---|---:|---:|---|---|---:|---|
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n2` | `f64` | 2 | 2 | `4169` | `EVO-X2` | 16 | 1 | 2959.814 / 2965.738 / 2979.661 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n3` | `f64` | 2 | 3 | `4171` | `EVO-X2` | 16 | 1 | 2969.675 / 2978.099 / 2983.102 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n4` | `f64` | 2 | 4 | `4172` | `EVO-X2` | 16 | 1 | 2966.006 / 2977.573 / 2980.643 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n2` | `f64` | 3 | 2 | `4173` | `EVO-X2` | 16 | 1 | 2968.883 / 2978.597 / 2982.473 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n3` | `f64` | 3 | 3 | `4174` | `EVO-X2` | 16 | 1 | 2967.785 / 2977.432 / 2983.344 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n4` | `f64` | 3 | 4 | `4175` | `EVO-X2` | 16 | 1 | 2968.451 / 2976.818 / 2979.612 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n2` | `f64` | 4 | 2 | `4176` | `EVO-X2` | 16 | 1 | 2973.738 / 2976.738 / 2981.474 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n3` | `f64` | 4 | 3 | `4177` | `EVO-X2` | 16 | 1 | 2970.068 / 2975.752 / 2983.232 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n4` | `f64` | 4 | 4 | `4178` | `EVO-X2` | 16 | 1 | 2968.477 / 2976.231 / 2982.409 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n2` | `c64` | 2 | 2 | `4179` | `EVO-X2` | 16 | 1 | 2965.252 / 2973.358 / 2983.638 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n3` | `c64` | 2 | 3 | `4180` | `EVO-X2` | 16 | 1 | 2965.379 / 2977.775 / 2985.286 | `scaling_cur_freq` | 27 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n4` | `c64` | 2 | 4 | `4181` | `EVO-X2` | 16 | 1 | 2966.278 / 2974.47 / 2978.296 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n2` | `c64` | 3 | 2 | `4182` | `EVO-X2` | 16 | 1 | 2960.894 / 2964.259 / 2976.552 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n3` | `c64` | 3 | 3 | `4183` | `EVO-X2` | 16 | 1 | 2962.172 / 2972.443 / 2977.454 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n4` | `c64` | 3 | 4 | `4184` | `EVO-X2` | 16 | 1 | 2961.805 / 2972.378 / 2975.004 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n2` | `c64` | 4 | 2 | `4185` | `EVO-X2` | 16 | 1 | 2962.67 / 2968.409 / 2978.137 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n3` | `c64` | 4 | 3 | `4186` | `EVO-X2` | 16 | 1 | 2960.408 / 2965.136 / 2976.26 | `scaling_cur_freq` | 28 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n4` | `c64` | 4 | 4 | `4187` | `EVO-X2` | 16 | 1 | 2962.969 / 2970.788 / 2977.433 | `scaling_cur_freq` | 27 / 0 | `PASS` |

## Gate-boundary rows (`m*n*k <= 16^3` below vs above)

| colmat_sha | dtype | k | n | m below | nano ns/row below | general ns/row below | m above | nano ns/row above | general ns/row above | nano/general above |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 2 | 1024 | 0.745 | 0.373 | 1025 | 0.750 | 0.383 | 1.959 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 3 | 682 | 0.881 | 0.497 | 683 | 0.863 | 0.484 | 1.785 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 4 | 512 | 0.950 | 0.628 | 513 | 0.939 | 0.612 | 1.535 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 2 | 682 | 0.882 | 0.466 | 683 | 0.882 | 0.460 | 1.917 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 3 | 455 | 0.980 | 0.616 | 456 | 0.977 | 0.572 | 1.710 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 4 | 341 | 1.166 | 0.741 | 342 | 1.148 | 0.738 | 1.555 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 2 | 512 | 0.956 | 0.553 | 513 | 1.000 | 0.570 | 1.756 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 3 | 341 | 1.181 | 0.680 | 342 | 1.166 | 0.689 | 1.692 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 4 | 256 | 1.418 | 0.910 | 257 | 1.388 | 0.882 | 1.573 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 2 | 1024 | 2.402 | 1.104 | 1025 | 2.436 | 1.360 | 1.792 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 3 | 682 | 3.962 | 1.325 | 683 | 3.911 | 1.328 | 2.945 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 4 | 512 | 4.427 | 1.669 | 513 | 4.566 | 1.710 | 2.671 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 2 | 682 | 2.765 | 1.150 | 683 | 2.785 | 1.213 | 2.296 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 3 | 455 | 4.384 | 1.530 | 456 | 4.399 | 1.398 | 3.147 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 4 | 341 | 5.069 | 2.072 | 342 | 5.117 | 2.099 | 2.437 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 2 | 512 | 3.249 | 1.510 | 513 | 3.422 | 1.446 | 2.366 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 3 | 341 | 5.061 | 1.880 | 342 | 5.096 | 1.845 | 2.763 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 4 | 256 | 5.847 | 2.467 | 257 | 5.958 | 2.390 | 2.493 |

## Files

- `rows.tsv`: all 288 measurement rows (colmat pin first column, job id, host, nproc, threads, MHz min/median/max, guard, both kernels' ns/row and ns/call).
- `cells.tsv`: per-cell summary (job id, MHz, guard).
- `draft-comment.md`: draft comment for colmat-rs#438 (not posted by this repository; the core lead posts it).
- `results/`: per-cell final TSV, raw probe TSV and meta JSON (full frequency samples and command).
- `logs/`: per-cell Slurm stdout logs.
- `jobs.tsv`: submitted cell -> sbatch job id -> `afterany` dependency chain.
- Harness: `p281-probe/` (Rust probe), `scripts/p281_438_run.py` (in-job frequency-sampled runner), `scripts/evo2/p281_438.sbatch`, `scripts/evo2/submit_p281_438.sh`, `scripts/p281_438_summarize.py`.

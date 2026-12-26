`6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` — colmat-rs main pin for p281.2 (colmat-rs#438 certified x86-64 timing set).

> **PIN WARNING:** A row at colmat-rs#472 / 67eb1322 measures the bisected regression, not the gate.

## Provenance

- colmat-rs pin: `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` (main HEAD when the measurement started; contains #478 `8b04bff659eb62fd895f97126b6db6ca30f26ef3`, #483 `11cdddaf3fe40e9a0254de636c55d727984049c0`, #482 `d2053f327476117420e41c1a97989ec41ed03acb`).
- Branch contains `origin/main` at `f5aff14df471358aa676aed645f94c5ae1280751` (branch base; no merge conflict with `main`).
- Kernel crates are the exact versions in the colmat-rs Cargo.lock at that pin: `nano-gemm = 0.2.2`, `t4a-private-gemm-x86 = 0.1.33` (the probe pins both exactly; `p281-probe/Cargo.lock` is committed).
- Harness revision: `ad02b2fbc0428333e958f0e4fee90a9ab58fe25f`; probe binary SHA-256 (same for all cells, rebuilt and checked inside every job): `85e486ab07a95ad500a76659380214f7e57c2332592d67f32f989e0ea1d45d1c`.
- Host / profile: `EVO-X2` (AMD Ryzen AI MAX+ 395, x86-64 AVX-512, 16 logical CPUs, SMT off, boost=0, governor=performance, `scaling_max_freq=3000000` kHz).
- Measurement date: 2026-12-26 (UTC), evo2 Slurm partition `perf`.

## Method

- `nano_gemm::planless` and the general kernel (`private_gemm_x86::gemm`, runtime AVX-512) were timed separately on the same column-major operands, 1 thread, 250 ms time-based priming per arm before best-of-9 timed loops, reported as `ns/row = ns/call / m`.
- Cells: `(dtype, k, n)` with `dtype in {f64, c64}`, `k, n in 2..=4` (18 cells). Each cell measures `m in {64, 128, 256, 257, 341, 342, 455, 456, 512, 513, 682, 683, 1024, 1025, 1638, 4096}` (16 rows per cell, 288 rows total). The grid contains both sides of the `m*n*k <= 16^3` gate for every `(k, n)` pair.
- One cell = one `sbatch --exclusive` `perf` job. The pilot cell (`f64-k2n2`) ran first; the remaining 17 jobs were submitted only after the pilot's frequency guard passed, chained linearly with `afterany` (never `afterok`).
- Each job rebuilds the probe (`cargo build --release --locked`), runs an idle gate on the allocated CPUs after the build, measures, then runs a post-measurement idle gate and power-state check; staged results are published to `results/` only after both post checks pass.
- In-cell frequency samples: the existing `FreqSampler` (`scripts/p100/measure.py`) sampled measured CPU 0 while the probe ran; on evo2 `/dev/cpu/*/msr` is not readable so the source is `scaling_cur_freq`, with idle `2,000,000` kHz samples excluded and never used as the MHz median. Observer CPUs 8-15. Guard floor 2,850,000 kHz; every accepted cell PASSED.
- Discarded attempt: job `4232` (`f64-k3n2`) measured with guard PASS but its post-measurement idle gate failed on a foreign `python3` process on CPU 15 (exit 75), so its staged result was not published and is preserved under `failed-evidence/4232/` and `logs/f64-k3n2-4232.out`. The cell was rerun as job `4283` (accepted).
- Every row carries the full 40-hex colmat pin as its first column; the 288 rows are in `rows.tsv`.

## Per-cell job ids and frequency guard

| colmat_sha | cell | dtype | k | n | sbatch job | host | nproc | threads | MHz min / median / max | freq source | active / idle samples | guard |
|---|---|---|---:|---:|---:|---|---:|---:|---|---|---:|---|
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n2` | `f64` | 2 | 2 | `4226` | `EVO-X2` | 16 | 1 | 2966.673 / 2982.705 / 2986.716 | `scaling_cur_freq` | 183 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n3` | `f64` | 2 | 3 | `4230` | `EVO-X2` | 16 | 1 | 2955.976 / 2974.383 / 2979.643 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k2n4` | `f64` | 2 | 4 | `4231` | `EVO-X2` | 16 | 1 | 2960.571 / 2975.373 / 2979.246 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n2` | `f64` | 3 | 2 | `4283` | `EVO-X2` | 16 | 1 | 2960.234 / 2975.164 / 2978.581 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n3` | `f64` | 3 | 3 | `4233` | `EVO-X2` | 16 | 1 | 2970.142 / 2987.707 / 2991.295 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k3n4` | `f64` | 3 | 4 | `4234` | `EVO-X2` | 16 | 1 | 2967.087 / 2986.671 / 2989.647 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n2` | `f64` | 4 | 2 | `4235` | `EVO-X2` | 16 | 1 | 2969.761 / 2983.843 / 2989.575 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n3` | `f64` | 4 | 3 | `4236` | `EVO-X2` | 16 | 1 | 2961.842 / 2980.938 / 2987.421 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64-k4n4` | `f64` | 4 | 4 | `4237` | `EVO-X2` | 16 | 1 | 2961.251 / 2981.547 / 2986.98 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n2` | `c64` | 2 | 2 | `4238` | `EVO-X2` | 16 | 1 | 2962.459 / 2981.706 / 2985.724 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n3` | `c64` | 2 | 3 | `4239` | `EVO-X2` | 16 | 1 | 2960.932 / 2982.114 / 2985.507 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k2n4` | `c64` | 2 | 4 | `4240` | `EVO-X2` | 16 | 1 | 2965.622 / 2982.568 / 2985.683 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n2` | `c64` | 3 | 2 | `4241` | `EVO-X2` | 16 | 1 | 2960.39 / 2982.163 / 2985.854 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n3` | `c64` | 3 | 3 | `4242` | `EVO-X2` | 16 | 1 | 2963.825 / 2981.506 / 2984.478 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k3n4` | `c64` | 3 | 4 | `4243` | `EVO-X2` | 16 | 1 | 2963.078 / 2982.539 / 2985.337 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n2` | `c64` | 4 | 2 | `4244` | `EVO-X2` | 16 | 1 | 2963.047 / 2982.131 / 2985.727 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n3` | `c64` | 4 | 3 | `4245` | `EVO-X2` | 16 | 1 | 2961.244 / 2981.495 / 2984.906 | `scaling_cur_freq` | 184 / 0 | `PASS` |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64-k4n4` | `c64` | 4 | 4 | `4246` | `EVO-X2` | 16 | 1 | 2961.552 / 2981.66 / 2984.232 | `scaling_cur_freq` | 185 / 0 | `PASS` |

## Gate-boundary rows (`m*n*k <= 16^3` below vs above)

| colmat_sha | dtype | k | n | m below | nano ns/row below | general ns/row below | m above | nano ns/row above | general ns/row above | nano/general above |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 2 | 1024 | 0.740 | 0.382 | 1025 | 0.756 | 0.383 | 1.974 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 3 | 682 | 0.879 | 0.480 | 683 | 0.881 | 0.481 | 1.834 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 2 | 4 | 512 | 0.946 | 0.627 | 513 | 0.939 | 0.604 | 1.555 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 2 | 682 | 0.907 | 0.469 | 683 | 0.924 | 0.478 | 1.932 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 3 | 455 | 0.978 | 0.649 | 456 | 0.982 | 0.578 | 1.698 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 3 | 4 | 341 | 1.162 | 0.738 | 342 | 1.159 | 0.729 | 1.589 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 2 | 512 | 0.972 | 0.472 | 513 | 1.047 | 0.546 | 1.918 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 3 | 341 | 1.172 | 0.679 | 342 | 1.156 | 0.681 | 1.698 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `f64` | 4 | 4 | 256 | 1.350 | 0.887 | 257 | 1.385 | 0.894 | 1.549 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 2 | 1024 | 2.325 | 1.073 | 1025 | 2.397 | 1.258 | 1.905 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 3 | 682 | 3.947 | 1.320 | 683 | 3.941 | 1.321 | 2.984 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 2 | 4 | 512 | 4.496 | 1.651 | 513 | 4.530 | 1.663 | 2.724 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 2 | 682 | 2.721 | 1.392 | 683 | 2.732 | 1.360 | 2.009 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 3 | 455 | 4.396 | 1.481 | 456 | 4.428 | 1.393 | 3.179 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 3 | 4 | 341 | 5.044 | 2.100 | 342 | 5.112 | 2.078 | 2.460 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 2 | 512 | 3.170 | 1.515 | 513 | 3.272 | 1.443 | 2.268 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 3 | 341 | 5.113 | 1.808 | 342 | 5.171 | 1.780 | 2.905 |
| `6a1b87878fa0ecee50ffcfc4e15e58ad0831e1ac` | `c64` | 4 | 4 | 256 | 5.798 | 2.478 | 257 | 5.923 | 2.537 | 2.335 |

## Files

- `rows.tsv`: all 288 measurement rows (colmat pin first column, job id, host, nproc, threads, MHz min/median/max, guard, both kernels' ns/row and ns/call).
- `cells.tsv`: per-cell summary (job id, MHz, guard).
- `draft-comment.md`: draft comment for colmat-rs#438 (not posted by this repository; the core lead posts it).
- `results/`: per-cell final TSV, raw probe TSV and meta JSON (full frequency samples, command, harness revision, binary SHA-256).
- `logs/`: per-cell Slurm stdout logs (including the discarded `4232` attempt).
- `failed-evidence/4232/`: staged artifacts from the rejected post-idle attempt (not part of `rows.tsv`).
- `jobs.tsv`: submitted cell -> sbatch job id -> `afterany` dependency chain, plus the `4283` rerun.
- Harness: `p281-probe/` (Rust probe), `scripts/p281_438_run.py` (in-job frequency-sampled runner), `scripts/evo2/p281_438.sbatch`, `scripts/evo2/submit_p281_438.sh`, `scripts/p281_438_summarize.py`.

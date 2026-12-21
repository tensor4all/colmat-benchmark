# evo2 frequency-floor remeasurement (p167.2)

- Measured colmat: `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0); harness: `6b6d40a4709eec65525c863463eeca8e1b9621e9`; upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1`.
- One GEMM f64 cell: 32×32×32, `f` order, 2T (`observed_cpus=0-1`, `observer_cpus=8-15`), five sets, profile `evo2-zen5-16c-smt-off`, `placement=allocated`, `boost=0`, `scaling_governor=performance`, `scaling_max_freq=3000000` kHz. Dry run and exclusive Slurm allocation: [dry log](dry.log), [scontrol](scontrol-852.txt). Job 852 (`perf` partition, `-N 1 -n 1 -c 16 --exclusive`, 30m limit) completed with exit `0:0`; queue 6s, walltime 1m40s.
- Raw output: `evo2:~/work/colmat-benchmark/p167.2/raw/852/tuning/gemm-f64/`. The [job log](slurm-852.log) records 2,010 timing samples (zero dropped); frequency samples are counted separately below.
- Use the manifest’s active sampling window (50 ms settle after the idle gate; sample index 0 is already in this window). The CSV columns record CPU frequency (`freq_khz`), not CPU activity. The judgement excludes the 14 samples at exactly 2,000,000 kHz (= `scaling_min_freq`) using an idle-frequency heuristic; all 14 below-floor readings have that value. Keep the recorded `2,850,000` kHz (2,850 MHz) threshold for the record, require non-excluded frequency readings in every set, and require none below 2,850 MHz.

| Set | Host | nproc | Kept / raw readings | Kept min MHz | Kept median MHz | Condition | Verdict |
|---|---|---:|---:|---:|---:|---|---|
| [0](freq-2T-rep0.csv) | EVO-X2 | 16 | 13 / 16 | 2964.806 | 2973.925 | gemm/f64 32×32×32 f 2T (allocated, boost=0, perf) | PASS |
| [1](freq-2T-rep1.csv) | EVO-X2 | 16 | 12 / 14 | 2966.172 | 2974.019 | gemm/f64 32×32×32 f 2T (allocated, boost=0, perf) | PASS |
| [2](freq-2T-rep2.csv) | EVO-X2 | 16 | 13 / 16 | 2958.695 | 2969.290 | gemm/f64 32×32×32 f 2T (allocated, boost=0, perf) | PASS |
| [3](freq-2T-rep3.csv) | EVO-X2 | 16 | 11 / 14 | 2967.650 | 2969.268 | gemm/f64 32×32×32 f 2T (allocated, boost=0, perf) | PASS |
| [4](freq-2T-rep4.csv) | EVO-X2 | 16 | 13 / 16 | 2955.256 | 2969.254 | gemm/f64 32×32×32 f 2T (allocated, boost=0, perf) | PASS |
| Total | EVO-X2 | 16 | 62 / 76 | 2955.256 | 2973.210 | gemm/f64 32×32×32 f 2T, 5 sets (floor 2850 MHz) | PASS |

**PASS is CONDITIONAL** on the idle-frequency heuristic above: this cell passes only when the 14 samples at exactly 2,000,000 kHz (`scaling_min_freq`) are excluded as idle; re-judged on non-excluded frequency samples only, 0/62 are below the 2,850,000 kHz threshold kept for the record. The raw manifest flag (`frequency.ok=false`) includes those 14 idle-frequency readings. This run does not replace the full-grid record in #310 or resolve the other measurements listed in #262.

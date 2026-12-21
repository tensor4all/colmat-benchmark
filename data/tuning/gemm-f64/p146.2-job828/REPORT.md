# evo2 frequency-floor remeasurement (p146.2)

- Measured colmat: `7b9ad9af145a9ee61eff22def10fdc9453562398` (0.35.0); harness: `5955f4c512ed1106aab218b842a6cb678f3025db`; upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1`.
- One GEMM f64 cell: 32×32×32, `f` order, 2T, five sets. Dry run and exclusive Slurm allocation: [dry log](dry.log), [scontrol](scontrol-828.txt). Job 828 completed with exit `0:0`; queue 3m30s, walltime 1m41s (30m limit).
- Raw output: `evo2:~/work/colmat-benchmark/p146.2/raw/828/tuning/gemm-f64/`. The [job log](slurm-828.log) records 2,010 timing samples (zero dropped); frequency samples are counted separately below.
- Use the manifest’s active sampling window (50 ms settle after the idle gate; sample index 0 is already in this window). The CSV columns record CPU frequency (`freq_khz`), not CPU activity. The judgement excludes the 14 samples at exactly 2,000,000 kHz (= `scaling_min_freq`) using an idle-frequency heuristic; all 14 below-floor readings have that value. Keep the recorded `2,850,000` kHz (2,850 MHz) threshold for the record, require non-excluded frequency readings in every set, and require none below 2,850 MHz.

| Set | Host | nproc | Kept / raw readings | Kept min MHz | Kept median MHz |
|---|---|---:|---:|---:|---:|
| [0](freq-2T-rep0.csv) | EVO-X2 | 16 | 14 / 16 | 2966.333 | 2975.194 |
| [1](freq-2T-rep1.csv) | EVO-X2 | 16 | 12 / 16 | 2966.039 | 2972.283 |
| [2](freq-2T-rep2.csv) | EVO-X2 | 16 | 11 / 14 | 2963.648 | 2967.631 |
| [3](freq-2T-rep3.csv) | EVO-X2 | 16 | 13 / 16 | 2963.222 | 2967.458 |
| [4](freq-2T-rep4.csv) | EVO-X2 | 16 | 14 / 16 | 2962.844 | 2968.438 |
| Total | EVO-X2 | 16 | 64 / 78 | 2962.844 | 2971.493 |

**PASS is CONDITIONAL** on the idle-frequency heuristic above: this cell passes only when the 14 samples at exactly 2,000,000 kHz (`scaling_min_freq`) are excluded as idle; re-judged on non-excluded frequency samples only, 0/64 are below the 2,850,000 kHz threshold kept for the record. The raw manifest flag includes those 14 idle-frequency readings. This run does not replace the full-grid record in #310 or resolve the other measurements listed in #262.

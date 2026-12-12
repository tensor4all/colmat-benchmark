# Per-cell frequency provenance for `pins/colmat.rev` = `7b9ad9af145a` (colmat 0.35.0)

Committed next to `pins/colmat.rev` so the host-frequency evidence for the six
`evo2-zen5-16c-smt-off` publication cells (#245, #249) is auditable from this
repository alone.

- **Pin:** `7b9ad9af145a9ee61eff22def10fdc9453562398` (colmat `0.35.0` / `colmat-traits` `0.26.0`, upstream `faer-v0.24.4` = `0539947ffb75`)
- **Host / profile:** `evo2` (hostname `EVO-X2`, Ryzen AI MAX+ 395), profile `evo2-zen5-16c-smt-off`
- **Host power state (verified in all six `run.yaml` manifests):** `governor=performance`, `cpufreq_boost=0` (boost off), `scaling_max_freq_khz=3000000` (3.0 GHz cap), `smt.active=0` (SMT off, 16 physical / 16 logical cores)
- **Campaign summary:** minimum highest-core frequency **2.965 GHz**, **0** samples below 2.85 GHz in any cell, maximum temperature **57.6 °C**

| cell | host (profile) | pin | suite / vendor | governor / boost / cap / SMT | samples | min (GHz) | mean (GHz) | max (GHz) | `< 2.85 GHz` | run directory |
|---|---|---|---|---|---:|---:|---:|---:|---:|---|
| 1 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels` / `mkl` | `performance` / off / 3.0 GHz / off | 1625 | 2.969 | 2.988 | 3.012 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261211T031808Z-7b9ad9af-small-mkl/` |
| 2 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels` / `openblas` | `performance` / off / 3.0 GHz / off | 577 | 2.965 | 2.988 | 3.012 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261211T075259Z-7b9ad9af-small-openblas/` |
| 3 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels` / `aocl` | `performance` / off / 3.0 GHz / off | 1524 | 2.967 | 2.989 | 3.023 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels/20261211T092729Z-7b9ad9af-small-aocl/` |
| 4 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels-large` / `mkl` | `performance` / off / 3.0 GHz / off | 819 | 2.969 | 2.993 | 3.016 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261211T134151Z-7b9ad9af-large-mkl/` |
| 5 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels-large` / `openblas` | `performance` / off / 3.0 GHz / off | 225 | 2.970 | 2.990 | 3.008 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261211T155921Z-7b9ad9af-large-openblas/` |
| 6 | `evo2` (`evo2-zen5-16c-smt-off`) | `7b9ad9af145a` | `colmat-kernels-large` / `aocl` | `performance` / off / 3.0 GHz / off | 1217 | 2.969 | 2.991 | 3.015 | 0 | `data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261211T163659Z-7b9ad9af-large-aocl/` |

## Provenance and toolkit status

All six runs were recorded with `campaign-toolkit` `0a2ff1bfa6c1` (before
`campaign_toolkit/frequency.py` existed), so their committed `run.yaml` manifests
carry no `threads.frequency` block and no `<csv>.freq.csv` sidecars. The numbers
above were transcribed from `~/work/evo2-0.35.0-r3/summary.txt` on `evo2` when
PR #245 landed.

The toolkit pin in `requirements.txt` (`20a2d84517f7`) carries
`campaign_toolkit/frequency.py` (introduced in `campaign-toolkit` commit
`149dc4b`, #119/#120, and refined through `142fa57`, #134), so future recordings
emit per-cell `<csv>.freq.csv` sidecars and `threads.frequency` summaries in
`run.yaml` directly.

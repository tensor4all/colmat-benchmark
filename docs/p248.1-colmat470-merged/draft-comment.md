Certified measurement on evo2 (EVO-X2, `evo2-zen5-16c-smt-off`, nproc=16).

- measured tree: `4a5347fb7a30fb629a918afb8969e2ac08be2b80` (local test merge of `215534a4077397ba5ca1b25543471d3fd36f7cac` into baseline `9ed2c94a669eeec703c35748b3cac72fa9327b68`)
- current PR head: `0dd9c784d1b045043947763799be7ecc23170cb7`; `git diff 4a5347fb7a30fb629a918afb8969e2ac08be2b80 0dd9c784d1b045043947763799be7ecc23170cb7 -- '*.rs' '*.toml'` is empty
- faer control: `0539947ffb757a739d7e703a7d2fa0c792a909c1`; harness: `64f1fdb86b3a5a0883e19f7b303c9028d4fb3755`; toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- one `sbatch -p bench --exclusive` job per cell, dry-run first, `afterany` chain, observer CPUs 8-15; host, MHz and nproc per row

Column-pivoted QR (`qp3`), 2 runs per cell, baseline -> candidate ms (candidate/baseline):

| shape | dtype | T | run 1 | run 2 |
|---|---|---:|---|---|
| 32 | f32 | 1 | `5373` 0.01128 -> 0.0102 (0.907x) | `5374` 0.0113 -> 0.01014 (0.896x) |
| 32 | f32 | 4 | `5375` 0.01192 -> 0.0107 (0.902x) | `5402` 0.01182 -> 0.01069 (0.906x) |
| 32 | f32 | 8 | `5135` 0.01191 -> 0.01081 (0.906x) | `5136` 0.01185 -> 0.0107 (0.907x) |
| 512 | f64 | 1 | `5377` 12.14 -> 9.889 (0.822x) | `5378` 12.11 -> 9.93 (0.832x) |
| 512 | f64 | 4 | `5379` 4.079 -> 3.79 (0.930x) | `5380` 4.093 -> 3.807 (0.930x) |
| 512 | f64 | 8 | `5137` 3.121 -> 3.01 (0.966x) | `5138` 3.114 -> 3.022 (0.971x) |
| 1656x772 | f64 | 1 | `5381` 105.4 -> 68.64 (0.651x) | `5382` 105.4 -> 68.59 (0.651x) |
| 1656x772 | f64 | 4 | `5383` 29.61 -> 20.57 (0.695x) | `5384` 29.65 -> 20.67 (0.697x) |
| 1656x772 | f64 | 8 | `5385` 17.12 -> 12.59 (0.736x) | `5386` 17.07 -> 12.56 (0.736x) |
| 1656x772 | c64 | 1 | `5387` 244.5 -> 180.7 (0.748x) | `5388` 245.1 -> 177.1 (0.723x) |
| 1656x772 | c64 | 4 | `5389` 65.63 -> 51.25 (0.778x) | `5390` 65.62 -> 51.55 (0.791x) |
| 1656x772 | c64 | 8 | `5391` 36.21 -> 29.37 (0.807x) | `5392` 36.15 -> 29.33 (0.813x) |

The `1656x772 c64 8T` cell: the faer control is 2.2 to 2.7 % faster in the candidate in all four runs (originals `5391` 0.9789, `5392` 0.9739; repeats `5403` 0.9775, `5404` 0.9773) — that is no noise but a difference of the two builds. No fifth run was made; observed colmat ratios are 0.803-0.813x.

Guards (4096x256 f64/c64 4T/8T, 2 runs each, 32/32 accepted): `qr_factor` 0.992-1.004x, `qr` 0.977-0.998x, `svd_thin` 0.994-1.004x, `svd_values` 0.992-1.006x. `householder_apply` (4096x256 and 8192x512, f64/c64, 4T/8T): 15/16 accepted, 0.973-1.014x; cell 17 run 2 (`5120`, 4096x256 f64 4T) refused faer control 0.9588 (repeat `5279` 1.0255).

Total 71 of 72 cell-runs accepted, 1 refused; 43 rows carry `frequency_below_floor: true` (recorded as recorded). The `1656x772 c64 8T` cell is accepted with the faer control difference of the two builds stated above. Record: tensor4all/colmat-benchmark branch `p248.1-colmat470-merged-rows` (`docs/p248.1-colmat470-merged/`).

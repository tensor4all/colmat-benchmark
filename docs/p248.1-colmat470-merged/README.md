# p248.1 colmat-rs#470 merged-tree record (evo2)

Baseline: `9ed2c94a669eeec703c35748b3cac72fa9327b68` (upstream main).
Measured tree: local test merge `4a5347fb7a30fb629a918afb8969e2ac08be2b80` of
`215534a4077397ba5ca1b25543471d3fd36f7cac` (colmat-rs#470 branch head) into the baseline.
The current colmat-rs#470 head is `0dd9c784d1b045043947763799be7ecc23170cb7` (rebased onto the
baseline); `git diff 4a5347fb7a30fb629a918afb8969e2ac08be2b80 0dd9c784d1b045043947763799be7ecc23170cb7 -- '*.rs' '*.toml'`
inside the colmat-rs clone is empty.
Suite: `colmat-470-merged` (`benchmarks/suites/colmat-470-merged.yaml`).
Harness: `6f51a4b07dd77a1c8f90ae55b61fd10ee5e7df16` for the first 26 cells, and
`64f1fdb86b3a5a0883e19f7b303c9028d4fb3755` (suite extension for the column-pivoted QR cells)
for the appended jobs. Campaign toolkit: `764e66540baf6577ccf2da340e620173637961b9`.
Upstream faer control: `0539947ffb757a739d7e703a7d2fa0c792a909c1`.
Host/profile: EVO-X2 (`evo2-zen5-16c-smt-off`), nproc=16, SMT off, boost=0,
governor=performance. Every cell is one `sbatch -p bench --exclusive` job; dry-run first,
`afterany` chain, observer CPUs `8-15`, `--reps 5 --aa 4 --prime-ms 250`. Host, candidate
manifest median MHz and nproc are recorded on every row of `rows.tsv`.

## Status

- **Grid:** 36 cells x 2 runs = 72 chain jobs (`jobs.tsv`, 5087-5138 and 5373-5392) plus 14
  repeats (`retry-jobs.tsv`, 5278-5288 and 5402-5404) = 86 attempts.
- **Accepted:** 69 of 72 cell-runs (`rows.tsv`); all 69 have `identity_differences: []`
  and every deciding faer control median reproduced the baseline.
- **Refused (3 cell-runs):**
  - cell 17 run 2 (job `5120`, `householder_apply` 4096x256 f64 4T): faer control median
    `0.9588` refused; repeat `5279` also refused (`1.0255`). No row accepted; `rows.tsv`
    records original `5120` with gate `control_refused`.
  - cell 36 runs 1 and 2 (jobs `5391`, `5392`, `qp3` 1656x772 c64 8T): faer control medians
    `0.9789` and `0.9739` refused; repeats `5403`, `5404` also refused (`0.9775`, `0.9773`).
    `rows.tsv` records the original jobs with gate `control_refused`; observed colmat ratios
    in the refused runs are 0.803-0.813x but are not certified.
- **Column-pivoted QR cells:** 12 cells x 2 runs = 24 runs; 22 accepted (including repeat
  `5402` for cell 28 run 2), 2 refused (cell 36 runs 1 and 2).
- **Guards:** `qr_factor`, `qr`, `svd_thin`, `svd_values` at 4096x256 f64/c64 4T/8T:
  32 of 32 runs accepted, ratios 0.977-1.006.
- **Householder:** `householder_apply` at 4096x256 and 8192x512 f64/c64 4T/8T: 15 of 16
  runs accepted, ratios 0.973-1.014; cell 17 run 2 refused as above.
- `frequency_below_floor: true` appears on 43 of 72 rows (recorded as recorded; no run was
  failed for it). Two accepted rows (cell 24 runs, jobs `5134`, `5288`) record MHz 2000.0000.
- Slurm job states: 69 COMPLETED (exit 0:0), 17 FAILED (exit 1:0, all faer control refusals);
  see `cell-status.tsv` and `retry-status.tsv`.

## Column-pivoted QR (qp3) rows

| shape | dtype | threads | run 1 (job, baseline → candidate ms, ratio) | run 2 (job, baseline → candidate ms, ratio) | gate |
|---|---|---:|---|---|---|
| 32 | f32 | 1 | `5373` 0.01128 → 0.0102, 0.907x | `5374` 0.0113 → 0.01014, 0.896x | accepted |
| 32 | f32 | 4 | `5375` 0.01192 → 0.0107, 0.902x | `5402` 0.01182 → 0.01069, 0.906x | accepted |
| 32 | f32 | 8 | `5135` 0.01191 → 0.01081, 0.906x | `5136` 0.01185 → 0.0107, 0.907x | accepted |
| 512 | f64 | 1 | `5377` 12.14 → 9.889, 0.822x | `5378` 12.11 → 9.93, 0.832x | accepted |
| 512 | f64 | 4 | `5379` 4.079 → 3.79, 0.930x | `5380` 4.093 → 3.807, 0.930x | accepted |
| 512 | f64 | 8 | `5137` 3.121 → 3.01, 0.966x | `5138` 3.114 → 3.022, 0.971x | accepted |
| 1656x772 | f64 | 1 | `5381` 105.4 → 68.64, 0.651x | `5382` 105.4 → 68.59, 0.651x | accepted |
| 1656x772 | f64 | 4 | `5383` 29.61 → 20.57, 0.695x | `5384` 29.65 → 20.67, 0.697x | accepted |
| 1656x772 | f64 | 8 | `5385` 17.12 → 12.59, 0.736x | `5386` 17.07 → 12.56, 0.736x | accepted |
| 1656x772 | c64 | 1 | `5387` 244.5 → 180.7, 0.748x | `5388` 245.1 → 177.1, 0.723x | accepted |
| 1656x772 | c64 | 4 | `5389` 65.63 → 51.25, 0.778x | `5390` 65.62 → 51.55, 0.791x | accepted |
| 1656x772 | c64 | 8 | `5391` 36.21 → 29.37, 0.807x | `5392` 36.15 → 29.33, 0.813x | control refused |

## Files

- `jobs.tsv`: 72 chain jobs (cell/run, job id, `afterany` dependency, candidate/baseline revs).
- `retry-jobs.tsv`: 14 repeat jobs (11 householder repeats 5278-5288, 3 colpiv repeats 5402-5404).
- `dry-runs.tsv`, `dry-runs-colpiv.tsv`, `retry-dry-runs.tsv`, `retry-colpiv-dry-runs.tsv`:
  `sbatch --test-only` dry-run passes for every submitted job.
- `rows.tsv`: 72 accepted/refused cell-run rows with host, MHz, nproc, medians, ratios, faer
  control, gate and identity differences.
- `attempts.tsv`: all 86 attempts (originals + repeats), including refused ones.
- `cell-status.tsv`, `retry-status.tsv`: Slurm jobcomp state/exitcode/runtime and compare gate.
- `run.sbatch`, `submit_p248.py`, `submit_colpiv.py`, `retry_p248.py`, `retry_colpiv.py`,
  `harvest_final.py`, `harvest_full.py`, `check_householder.py`: archived harness scripts.
- `draft-comment.md`: draft comment for colmat-rs#470.

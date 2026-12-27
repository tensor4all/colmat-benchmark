# p312.1: colmat-rs #496 timing (candidate `1a44443e` vs parent `9ed2c94a`)

- candidate: `1a44443eeff3485e98c49ddc1d61b6178080bd6b` (squash merge of colmat-rs #496 on main)
- baseline: `9ed2c94a669eeec703c35748b3cac72fa9327b68` (its parent)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: colmat-benchmark `p312.1-colmat496-rows` at `6fe1e609e323f63f0a7ac9d5d7f0d64ef4c1ade9` (adds `benchmarks/suites/colmat-496-guards.yaml` only)
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off, boost=0, governor=performance, 3.0 GHz cap, 2.85 GHz floor
- evo2 work directory: `~/work/p312.1-colmat496/` (results stay on the measuring host; only record rows are copied here)

## Grid

32 cells x 2 independent runs = 64 `sbatch -p bench --exclusive` jobs, chained with
`afterany` from job `5138` (the tail of the p248.1 #470 chain; the live chain is
`5289`–`5352`, first job `5289` with dependency `afterany:5138`). An earlier
submission `5203`–`5266` failed before any measurement because the baseline and
candidate checkouts were git worktrees (`build_for_faer_rev.sh` requires a `.git`
directory); all its jobs were cancelled and the checkouts replaced with normal
clones. That attempt is kept in
[jobs-attempt1-failed-checkout-worktree.tsv](jobs-attempt1-failed-checkout-worktree.tsv).

1. Guards (24 cells, 48 jobs): `svd_values`, `svd_thin`, `qr_factor`, `qr` at
   1T/4T/8T, f64/c64, shape 4096x256, order f. Each job runs baseline and candidate
   with the colmat-benchmark harness (`record_run.py` + `fbench verify` +
   `candidate_compare.py`), same machinery as colmat-rs#468/#470.
2. Target (8 cells, 16 jobs): the tlinalg-rs#143 driver's `panel` (the panel
   routine: one reflector applied on the target columns) and `whole` (the whole
   compact QR call of the tlinalg-rs#143 path) at 1024x256 and 4096x256, 4T/8T,
   f64. Each job runs baseline and candidate binaries in the same exclusive
   allocation with `HH143_APPROACH=control`, `HH143_REPEATS=7`, and records the
   driver's own residual/orthogonality accuracy check.

The tlinalg-rs#143 driver (`householder::issue143::benchmark`) comes from the
tlinalg-rs branch prototype at `f9ea954` (`crates/tlinalg/src/householder/issue143.rs`),
built twice against colmat-rs `9ed2c94a` and `1a44443e` (path patch). Binaries on
evo2: `bin/tlinalg-143-baseline` (sha256 `455d3963f1a0f8767f2a59a00f5672a1c2315c47c9d1e702655bc97fdc3d781d`)
and `bin/tlinalg-143-candidate` (sha256 `7f1b68b5192f5db91d9f0925c55c1b446a0d10b4fe5fa4b5df1a5085bff631d3`).
fbench has no single-reflector or tlinalg compact-QR family, so the target cells
use this driver's own accuracy check rather than `fbench verify`.

## Submission

All 64 dry runs (`sbatch --test-only`) passed; see [dry-runs.tsv](dry-runs.tsv)
and [jobs.tsv](jobs.tsv). Each live job's `-t` was read back with `scontrol show
job`: `01:15:00` for guards, `00:30:00` for targets.

The three refused 4T guard cell-runs were dry-run once (`5393`–`5395`, all PASS,
[dry-runs-repeats.tsv](dry-runs-repeats.tsv)) and submitted once each at the tail
of the chain with `afterany`: `5396` (cell 11 run 2, `afterany:5352`), `5397`
(cell 17 run 1, `afterany:5396`) and `5398` (cell 23 run 1, `afterany:5397`);
see [jobs-repeats.tsv](jobs-repeats.tsv) and the tail of [jobs.tsv](jobs.tsv).
All three repeats completed on 2026-12-27 (`5396` 00:01:44, `5397` 00:02:03,
`5398` 00:01:42) and their rows were harvested. No other cell was repeated.

## Status

Chain `5289`–`5352` completed on 2026-12-27 around 12:00 JST; the three repeat
jobs `5396`–`5398` completed at 13:20 JST. Harvested rows:
**63 rows** (47 guard rows + 16 target rows) from the 64 chain cell-runs and the
three repeats, all with `identity_differences: []` and every guard row with
`faer_control_reproduces: true`; 20 rows carry `frequency_below_floor: true`
as recorded. Four guard cell-runs were refused by `candidate_compare` on a faer
control jump (no `compare.json`): jobs `5310` (cell 11 run 2, `svd_thin` c64 4T),
`5321` (cell 17 run 1, `qr_factor` c64 4T), `5333` (cell 23 run 1, `qr` c64 4T)
and `5336` (cell 24 run 2, `qr` c64 8T). See
[failed-cells.tsv](failed-cells.tsv) and [cell-status.tsv](cell-status.tsv).
The three 4T cells were repeated once as jobs `5396`–`5398` (COMPLETED, rows
harvested); cell 24 run 2 (`5336`) was not repeated and remains missing.

**Decision (owner, 2026-12-27 11:15): colmat-rs#496 was REVERTED on these rows,
and the revert stands after the three 4T repeats.** c64 `qr_factor` gained 1–2 %
at 4T and 8T (cell 17 median 0.9828, cell 18 median 0.9895); every other guard
lost or stayed: c64 `qr` was ~0.9 % faster / flat (cell 23 median 0.9906, with
8T run 2 job `5336` missing), c64 `svd_values` / `svd_thin` regressed 2.5–3.8 %
(1.0287 / 1.0380 and 1.0252 / 1.0343), and all f64 guards regressed 0.7–1.7 %
(`svd_values` 1.0115 / 1.0146, `svd_thin` 1.0070 / 1.0088, `qr_factor`
1.0168 / 1.0169, `qr` 1.0169 / 1.0123; `qr` f64 8T slower within spread). The
four refused chain jobs are in [failed-cells.tsv](failed-cells.tsv); the three
refused 4T cells were repeated once (`5396`–`5398`) and harvested, while cell 24
run 2 (`5336`) stays missing.

## Files

- [rows.tsv](rows.tsv): 63 harvested rows (47 guard + 16 target) with the full
  candidate/baseline revisions, job id, cell id, run, host, MHz, nproc, family,
  shape, dtype, threads, regime, order, medians, ratios, faer control, frequency
  floor, identity differences and run directory names.
- [summary.tsv](summary.tsv): per-cell two-run medians, spread and
  `slower_beyond_spread_both` classification.
- [failed-cells.tsv](failed-cells.tsv): the four refused chain jobs.
- [cell-status.tsv](cell-status.tsv): Slurm state and harvest status for all 64
  chain jobs plus the three repeat jobs (67 jobs).
- [jobs.tsv](jobs.tsv): live chain `5289`–`5352` plus the three repeat jobs
  `5396`–`5398`; [jobs-repeats.tsv](jobs-repeats.tsv) is the repeat-only copy.
- [dry-runs.tsv](dry-runs.tsv): 64 chain dry runs;
  [dry-runs-repeats.tsv](dry-runs-repeats.tsv): the three repeat dry runs.
- [jobs-attempt1-failed-checkout-worktree.tsv](jobs-attempt1-failed-checkout-worktree.tsv):
  the cancelled `5203`–`5266` submission.
- [draft-comment.md](draft-comment.md): upstream comment draft for colmat-rs#496.

## Per-cell results

Ratios are `candidate_median_ms / baseline_median_ms` (greater than 1 means the
candidate is slower). Spread is `max(r1, r2) - min(r1, r2)`; a cell is "slower
beyond spread in both runs" when `min(r1, r2) - 1 > spread`.

| Cell | Family | Shape | dtype | Threads | Regime | Run 1 (job, ratio) | Run 2 (job, ratio) | Median ratio | Spread | Slower beyond spread in both runs |
|---:|---|---|---|---:|---|---|---|---:|---:|---|
| 1 | `svd_values` | 4096x256 | f64 | 1 | guards | 5289 (1.0075) | 5290 (1.0107) | 1.0091 | 0.0032 | true |
| 2 | `svd_values` | 4096x256 | f64 | 4 | guards | 5291 (1.0109) | 5292 (1.0122) | 1.0115 | 0.0014 | true |
| 3 | `svd_values` | 4096x256 | f64 | 8 | guards | 5293 (1.0155) | 5294 (1.0136) | 1.0146 | 0.0019 | true |
| 4 | `svd_values` | 4096x256 | c64 | 1 | guards | 5295 (0.9974) | 5296 (1.0038) | 1.0006 | 0.0064 | false |
| 5 | `svd_values` | 4096x256 | c64 | 4 | guards | 5297 (1.0290) | 5298 (1.0285) | 1.0287 | 0.0005 | true |
| 6 | `svd_values` | 4096x256 | c64 | 8 | guards | 5299 (1.0382) | 5300 (1.0378) | 1.0380 | 0.0004 | true |
| 7 | `svd_thin` | 4096x256 | f64 | 1 | guards | 5301 (1.0077) | 5302 (1.0008) | 1.0043 | 0.0069 | false |
| 8 | `svd_thin` | 4096x256 | f64 | 4 | guards | 5303 (1.0073) | 5304 (1.0068) | 1.0070 | 0.0005 | true |
| 9 | `svd_thin` | 4096x256 | f64 | 8 | guards | 5305 (1.0099) | 5306 (1.0077) | 1.0088 | 0.0022 | true |
| 10 | `svd_thin` | 4096x256 | c64 | 1 | guards | 5307 (1.0113) | 5308 (1.0090) | 1.0102 | 0.0023 | true |
| 11 | `svd_thin` | 4096x256 | c64 | 4 | guards | 5309 (1.0265) | 5396 (1.0239) | 1.0252 | 0.0026 | true |
| 12 | `svd_thin` | 4096x256 | c64 | 8 | guards | 5311 (1.0331) | 5312 (1.0354) | 1.0343 | 0.0023 | true |
| 13 | `qr_factor` | 4096x256 | f64 | 1 | guards | 5313 (1.0101) | 5314 (1.0104) | 1.0102 | 0.0003 | true |
| 14 | `qr_factor` | 4096x256 | f64 | 4 | guards | 5315 (1.0167) | 5316 (1.0169) | 1.0168 | 0.0003 | true |
| 15 | `qr_factor` | 4096x256 | f64 | 8 | guards | 5317 (1.0214) | 5318 (1.0124) | 1.0169 | 0.0090 | true |
| 16 | `qr_factor` | 4096x256 | c64 | 1 | guards | 5319 (0.9962) | 5320 (0.9914) | 0.9938 | 0.0049 | false |
| 17 | `qr_factor` | 4096x256 | c64 | 4 | guards | 5397 (0.9818) | 5322 (0.9838) | 0.9828 | 0.0020 | false |
| 18 | `qr_factor` | 4096x256 | c64 | 8 | guards | 5323 (1.0001) | 5324 (0.9789) | 0.9895 | 0.0212 | false |
| 19 | `qr` | 4096x256 | f64 | 1 | guards | 5325 (1.0049) | 5326 (1.0042) | 1.0045 | 0.0007 | true |
| 20 | `qr` | 4096x256 | f64 | 4 | guards | 5327 (1.0133) | 5328 (1.0205) | 1.0169 | 0.0072 | true |
| 21 | `qr` | 4096x256 | f64 | 8 | guards | 5329 (1.0048) | 5330 (1.0197) | 1.0123 | 0.0150 | false |
| 22 | `qr` | 4096x256 | c64 | 1 | guards | 5331 (0.9882) | 5332 (1.0034) | 0.9958 | 0.0152 | false |
| 23 | `qr` | 4096x256 | c64 | 4 | guards | 5398 (0.9888) | 5334 (0.9923) | 0.9906 | 0.0035 | false |
| 24 | `qr` | 4096x256 | c64 | 8 | guards | 5335 (0.9908) | refused (5336) | — | — | — |
| 25 | `panel` | 1024x256 | f64 | 4 | target | 5337 (0.7035) | 5338 (0.7046) | 0.7040 | 0.0011 | false |
| 26 | `panel` | 1024x256 | f64 | 8 | target | 5339 (0.7178) | 5340 (0.7218) | 0.7198 | 0.0040 | false |
| 27 | `panel` | 4096x256 | f64 | 4 | target | 5341 (0.8715) | 5342 (0.8641) | 0.8678 | 0.0073 | false |
| 28 | `panel` | 4096x256 | f64 | 8 | target | 5343 (0.8051) | 5344 (0.8094) | 0.8072 | 0.0043 | false |
| 29 | `whole` | 1024x256 | f64 | 4 | target | 5345 (0.8379) | 5346 (0.8449) | 0.8414 | 0.0071 | false |
| 30 | `whole` | 1024x256 | f64 | 8 | target | 5347 (0.8170) | 5348 (0.8199) | 0.8185 | 0.0029 | false |
| 31 | `whole` | 4096x256 | f64 | 4 | target | 5349 (0.9711) | 5350 (0.9513) | 0.9612 | 0.0198 | false |
| 32 | `whole` | 4096x256 | f64 | 8 | target | 5351 (0.8987) | 5352 (0.9139) | 0.9063 | 0.0153 | false |

## Missing cells

Only cell 24 run 2 remains missing after the three repeats. The four refused
chain jobs are:

| Cell | Run | Job | Family | dtype | Threads | State | Note |
|---:|---:|---:|---|---|---:|---|---|
| 11 | 2 | 5310 | `svd_thin` | c64 | 4 | FAILED | faer control median ratio 0.946311 did not reproduce the baseline; no `compare.json`; repeated as `5396` (COMPLETED, row harvested, ratio 1.0239) |
| 17 | 1 | 5321 | `qr_factor` | c64 | 4 | FAILED | faer control median ratio 0.958574 did not reproduce the baseline; no `compare.json`; repeated as `5397` (COMPLETED, row harvested, ratio 0.9818) |
| 23 | 1 | 5333 | `qr` | c64 | 4 | FAILED | faer control median ratio 0.761812 did not reproduce the baseline; no `compare.json`; repeated as `5398` (COMPLETED, row harvested, ratio 0.9888) |
| 24 | 2 | 5336 | `qr` | c64 | 8 | FAILED | faer control median ratio 0.751510 did not reproduce the baseline; no `compare.json`; not repeated |

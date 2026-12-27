## colmat-rs#496 timing on evo2 (p312.1)

- candidate `1a44443eeff3485e98c49ddc1d61b6178080bd6b` (squash merge of #496) vs its parent `9ed2c94a669eeec703c35748b3cac72fa9327b68`, upstream faer `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`), evo2 `EVO-X2` (`evo2-zen5-16c-smt-off`, 16 CPUs, SMT off, boost 0, performance governor).
- Recorded rows: tensor4all/colmat-benchmark PR #402, `docs/p312.1-colmat496/rows.tsv` (63 rows: 47 guard rows + 16 target rows from the completed 64-job chain `5289`–`5352`; 4 guard cell-runs refused by the faer control check, and the 3 refused 4T guard cells were repeated once as jobs `5396`–`5398`, all completed and harvested; cell 24 run 2 stays refused and was not repeated).
- **colmat-rs#496 was REVERTED on these rows (owner, 2026-12-27 11:15): every guard at 4T/8T was slower in both runs (c64 3–4 %, f64 1–2 %, control reproduces); a refused cell stays refused.**
- The target cells (`panel`/`whole` from the tlinalg-rs#143 driver) measured 0.70–0.96× (candidate faster); the decision above is on the guard rows.

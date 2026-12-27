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

## Status

Chain submitted 2026-12-27 09:59 JST (jobs `5289`–`5352`); rows pending.

da138124a6f7144757e1e0ee9d997188c6428f37 — candidate
64de0de38e1df81060ea2572d83521b9cc865b87 — baseline

# p233.2: colmat-rs #468 adoption worklog

The block Householder row-split change directly affects `householder_apply`. Tall QR factorization, explicit QR, and the two SVD modes are downstream guards. GEMM and LU are collateral controls.

The existing fbench adapter binds basis and target widths for tall Householder fixtures. Of the six approved shapes only `4096x256/256` is representable; the other 60 target cells (five shapes × two dtypes × two orders × three budgets) cannot be measured without a different fixture. The harness declares all four tall guard families. The adoption grid caps at 8T; neither the issue #40 scaling curve nor its separate OpenBLAS comparison is part of #468 acceptance.

## Provenance (re-measurement at harness main after PR #373)

- candidate: `da138124a6f7144757e1e0ee9d997188c6428f37` (colmat-rs #468 head; `6d6e727e` is never measured)
- baseline: `64de0de38e1df81060ea2572d83521b9cc865b87` (parent named by the owner instruction)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `eaee674cc7fc5985ce477045188e0dd92e930688` = colmat-benchmark `main` `8237bb8201f196ad799a0f0598a8930057ef8da7` (includes PR #373) plus the two suite declarations (`benchmarks/suites/colmat-468-{c,f}.yaml`) only; no harness code edited
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off, boost=0, governor=performance, 3.0 GHz cap
- evo2 work directory: `~/work/468-da138124/` (results stay on the measuring host; only record rows are copied here)

## Submission and dry runs

All 30 cells passed `sbatch --test-only` (dry-run job ids 4434–4463) before any live submission; see `dry-runs.tsv`. They were submitted as one `sbatch -p bench --exclusive` job per cell, chained with `afterany`, jobs 4464–4493 (`jobs.tsv`). Each job measures baseline and candidate in the same exclusive allocation with `--reps 5 --aa 4 --prime-ms 250`; observer CPUs `8-15`.

## Status

Submitted 2026-12-27 01:11 JST (2026-12-26 16:11 UTC); no rows harvested yet (0 baseline, 0 candidate).

At 2026-12-27 02:14 JST Slurm reported job `4464` PENDING with reason
`Nodes_required_for_job_are_DOWN,_DRAINED_or_reserved_for_jobs_in_higher_priority_partitions`
and `StartTime=2026-12-27T03:59:00` JST; the `afterany` chain `4464`–`4493` waits behind it.

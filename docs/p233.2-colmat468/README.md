da138124a6f7144757e1e0ee9d997188c6428f37 — candidate
64de0de38e1df81060ea2572d83521b9cc865b87 — baseline

# p233.2: colmat-rs #468 adoption worklog

The block Householder row-split change directly affects `householder_apply`. Tall QR factorization, explicit QR, and the two SVD modes are downstream guards. GEMM and LU are collateral controls.

The existing fbench adapter binds basis and target widths for tall Householder fixtures. Of the six approved shapes only `4096x256/256` is representable; the other 60 target cells (five shapes × two dtypes × two orders × three budgets) cannot be measured without a different fixture. The harness declares all four tall guard families. The adoption grid caps at 8T; neither the issue #40 scaling curve nor its separate OpenBLAS comparison is part of #468 acceptance.

evo2 work directory: `~/work/p233.2-colmat468/`. Reuses p248.1 harness `ef20b39845384c5ff82a5c3d46ed845a23946e8f` and its `pilot-main-bench75.sbatch` as the starting point. The staged `run.sbatch` is in that host directory.

Queue snapshot: job 2856 running on EVO-X2; 2857–2864 dependency-pending. First submitted job 2901 depends on 2864; the chain ends at 2930. All 30 submissions passed Slurm test-only. First dry-run estimate: 2026-12-25 12:20 JST. At 08:13 JST on December 25, the `squeue --start` snapshot showed continuation jobs 2862–2864 and campaign jobs 2901–2930 pending on dependencies, with no scheduler start time. No benchmark rows harvested yet (0 baseline, 0 candidate).

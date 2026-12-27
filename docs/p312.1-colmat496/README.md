# p312.1: colmat-rs #496 timing (candidate `1a44443e` vs parent `9ed2c94a`)

Work in progress. Guard and target cells are recorded under
`~/work/p312.1-colmat496/` on evo2 (one cell = one `sbatch --exclusive` job,
two independent runs per cell, `afterany` chain starting after the p248.1
chain). Guards use the `colmat-benchmark` harness (`fbench verify`,
`candidate_compare.py`); target cells use the tlinalg-rs#143 driver (`panel`
and `whole` metrics) built against the same two colmat revisions.

- candidate: `1a44443eeff3485e98c49ddc1d61b6178080bd6b`
- baseline: `9ed2c94a669eeec703c35748b3cac72fa9327b68`

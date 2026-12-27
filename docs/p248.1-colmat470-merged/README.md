# p248.1 colmat-rs#470 merged-tree harness (evo2)

Baseline: `9ed2c94a669eeec703c35748b3cac72fa9327b68` (upstream main).
Measured tree: local test merge `4a5347fb7a30fb629a918afb8969e2ac08be2b80` of
`215534a4077397ba5ca1b25543471d3fd36f7cac` (colmat-rs#470 branch head) into the baseline.
Suite: `colmat-470-merged` (`benchmarks/suites/colmat-470-merged.yaml`).
Harness: `6f51a4b07dd77a1c8f90ae55b61fd10ee5e7df16` for the first 26 cells, and
`64f1fdb86b3a5a0883e19f7b303c9028d4fb3755` (suite extension for the column-pivoted QR cells)
for the appended jobs.

`jobs.tsv` is the chain record for all merged-tree cells. `submit_p248.py` submitted the
original 26 cells (52 runs); `submit_colpiv.py` adds the 10 missing column-pivoted QR
cells (cell ids 27-36, 20 runs) on the same baseline/merged pair, because cells 25
(`qp3 32 f32 8T`) and 26 (`qp3 512 f64 8T`) are already in `jobs.tsv` and certified.
`retry_p248.py` records the householder_apply repeats.

# p281.6: colmat-rs#438 quiet-host evo2 acceptance row (before/after `colmat::matmul`)

BEFORE = `7b9ad9af145a9ee61eff22def10fdc9453562398` (colmat 0.35.0; the same before
revision as p281.5).
AFTER = `ab8af9df84e730a7fffcbe39fb53e5db096a528d` (colmat 0.37.0, the current pin;
not `8b04bff659eb62fd895f97126b6db6ca30f26ef3`).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).

## Cells

21 cells: the 12 small cells of p281.5 plus the 9 large cells, all on the evo2
profile `evo2-zen5-16c-smt-off` (16 CPUs, SMT off, boost=0, governor performance,
3.0 GHz cap).

- `colmat-kernels` (12): vendors mkl/openblas/aocl x threads 1/4/8/16; dtypes
  `f64,c64,f32,c32`; gemm regimes `gemm-small,gemm-mid,gemm-tall,gemm-wide`.
- `colmat-kernels-large` (9): vendors mkl/openblas/aocl x threads 4/8/16; dtypes
  `f64,c64`; gemm regime `gemm-large` (1024^3 and 1536^3). The adoption-only
  `gemm-huge` tier (2048/3072/4096) is not measured, as on the published evo2
  large pages.

The cell list, revisions, harness commit and nice/time limit per cell are in
`cells.tsv`; the submitted job ids and `afterany` chain are in `jobs.tsv`.

## Method

One cell = one exclusive `perf` Slurm job on evo2, measuring the before revision
then the after revision back-to-back in the same allocation with
`scripts/record_run.py` (`--reps 5 --aa 3 --prime-ms 250 --no-publish
--allow-local-commits`), 00:55:00 time limit, class A nice 15500 (10000 + 100 x 55),
job name prefix `A-p281.6-`, `--partition=perf --exclusive --mem=29000M`. The 21
jobs form one `afterany` chain in `cells.tsv` order; no dependency links this
comparison to any other. `sbatch --test-only` is run once per suite shape
(small, large) before submission.

Harness `8237bb8201f196ad799a0f0598a8930057ef8da7` is used for every cell except
the two `aocl-16t` cells (`small-aocl-16t`, `large-aocl-16t`), which use
`eb5509c3976afe7b48d8090cf6605e40765cc2b8` (p276.2 pinned workers, needed for
aocl-16t `gemm-small`), as in p281.5. Toolkit
`764e66540baf6577ccf2da340e620173637961b9` (includes campaign-toolkit#209).

## Jobs

All 21 jobs were submitted on 2027-01-01T23:19:44Z, nice 15500, time limit
00:55:00, as one `afterany` chain (see `jobs.tsv`):

| cell | job | dependency |
|---|---:|---|
| `small-mkl-1t` | 10946 | none |
| `small-mkl-4t` | 10947 | afterany:10946 |
| `small-mkl-8t` | 10948 | afterany:10947 |
| `small-mkl-16t` | 10949 | afterany:10948 |
| `small-openblas-1t` | 10950 | afterany:10949 |
| `small-openblas-4t` | 10951 | afterany:10950 |
| `small-openblas-8t` | 10952 | afterany:10951 |
| `small-openblas-16t` | 10953 | afterany:10952 |
| `small-aocl-1t` | 10954 | afterany:10953 |
| `small-aocl-4t` | 10955 | afterany:10954 |
| `small-aocl-8t` | 10956 | afterany:10955 |
| `small-aocl-16t` | 10957 | afterany:10956 |
| `large-mkl-4t` | 10959 | afterany:10957 |
| `large-mkl-8t` | 10960 | afterany:10959 |
| `large-mkl-16t` | 10961 | afterany:10960 |
| `large-openblas-4t` | 10962 | afterany:10961 |
| `large-openblas-8t` | 10963 | afterany:10962 |
| `large-openblas-16t` | 10964 | afterany:10963 |
| `large-aocl-4t` | 10965 | afterany:10964 |
| `large-aocl-8t` | 10966 | afterany:10965 |
| `large-aocl-16t` | 10967 | afterany:10966 |

## Staging and submission on evo2

Results root on evo2: `~/work/p281.6/` (`harness/`, `toolkit/`, `before/`,
`after/`, `upstream/`, `results/`, `logs/`, `cells.tsv`, `jobs.tsv`,
`run.sbatch`, `submit_p281_6.sh`, `harvest.py`). The job scripts start with
`cd "$SLURM_SUBMIT_DIR"` and are submitted from `~/work/p281.6`.

```sh
cd ~/work/p281.6
bash submit_p281_6.sh --work-root ~/work/p281.6 --dry-run
bash submit_p281_6.sh --work-root ~/work/p281.6 --submit
```

## Harvest

After the 21 jobs finish, on the host that has `~/work/p281.6/results`:

```sh
python3 harvest.py --work-root ~/work/p281.6 --out ~/work/p281.6
```

`harvest.py` writes `rows.tsv` (one row per cell: job id, host, nproc, active-only
MHz min/median/mean and sample counts for both arms, colmat/faer/vendor round-total
ratios, allocation/frequency verdicts, 3% band) and `case-ratios.tsv` (per-case
before/after medians and ratios for all engines). Active MHz excludes the exact
2,000,000 kHz idle P-state samples. Copy both TSVs and the per-cell results into
this probe directory when recording the outcome.

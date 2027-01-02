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

All 21 jobs are `COMPLETED` with exit code `0:0` (`jobcomp.log` lines for
10946–10957 and 10959–10967; job 10958 was never used).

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

## Harvest results

Harvested on evo2 from `~/work/p281.6` (21 cells, 3960 case ratios; `rows.tsv`,
`case-ratios.tsv` and `results/` in this directory, with `/home/` paths and the
user name sanitized). All cells report `allocation_ok=True` and
`frequency_ok=True`; active MHz medians are ~2966–2979 MHz on both arms. The
committed `harvest.py` skips `run*.freq.csv` files in `read_arm` (the original
glob `run[0-9]-*.csv` also matched them and discarded the run totals).

| cell | job | before ms | after ms | colmat ratio | faer % | vendor % | within 3% |
|---|---:|---:|---:|---:|---:|---:|---|
| `small-mkl-1t` | 10946 | 5.719874 | 5.739770 | 1.0035 (+0.35%) | -0.28% | +0.07% | True |
| `small-mkl-4t` | 10947 | 1.452417 | 1.460203 | 1.0054 (+0.54%) | -0.58% | -0.09% | True |
| `small-mkl-8t` | 10948 | 0.733686 | 0.741287 | 1.0104 (+1.04%) | -2.48% | -1.14% | True |
| `small-mkl-16t` | 10949 | 0.416866 | 0.422349 | 1.0132 (+1.32%) | +0.22% | -11.24% | True |
| `small-openblas-1t` | 10950 | 5.717828 | 5.728408 | 1.0019 (+0.19%) | -0.06% | -0.10% | True |
| `small-openblas-4t` | 10951 | 1.453284 | 1.460005 | 1.0046 (+0.46%) | -0.22% | +0.25% | True |
| `small-openblas-8t` | 10952 | 0.733058 | 0.740898 | 1.0107 (+1.07%) | +0.46% | +0.47% | True |
| `small-openblas-16t` | 10953 | 0.414957 | 0.424608 | 1.0233 (+2.33%) | -0.46% | +0.44% | True |
| `small-aocl-1t` | 10954 | 5.720517 | 5.721879 | 1.0002 (+0.02%) | +0.03% | +0.22% | True |
| `small-aocl-4t` | 10955 | 1.448895 | 1.453654 | 1.0033 (+0.33%) | +0.69% | -0.09% | True |
| `small-aocl-8t` | 10956 | 0.733535 | 0.736777 | 1.0044 (+0.44%) | -0.56% | +0.30% | True |
| `small-aocl-16t` | 10957 | 0.429267 | 0.420330 | 0.9792 (-2.08%) | +0.86% | +0.83% | True |
| `large-mkl-4t` | 10959 | 264.581311 | 264.189628 | 0.9985 (-0.15%) | -0.30% | +0.06% | True |
| `large-mkl-8t` | 10960 | 134.878384 | 134.583275 | 0.9978 (-0.22%) | +0.11% | -2.53% | True |
| `large-mkl-16t` | 10961 | 76.981136 | 77.472647 | 1.0064 (+0.64%) | +0.17% | -0.98% | True |
| `large-openblas-4t` | 10962 | 264.509890 | 264.589736 | 1.0003 (+0.03%) | -0.29% | -0.20% | True |
| `large-openblas-8t` | 10963 | 134.512472 | 135.070815 | 1.0042 (+0.42%) | +0.01% | +0.03% | True |
| `large-openblas-16t` | 10964 | 77.427665 | 77.979765 | 1.0071 (+0.71%) | +0.50% | -2.77% | True |
| `large-aocl-4t` | 10965 | 264.766595 | 264.410663 | 0.9987 (-0.13%) | -0.06% | +0.38% | True |
| `large-aocl-8t` | 10966 | 134.389787 | 134.343488 | 0.9997 (-0.03%) | -0.26% | -0.42% | True |
| `large-aocl-16t` | 10967 | 77.198776 | 77.485909 | 1.0037 (+0.37%) | +0.01% | -1.02% | True |

**16T verdict**: all six 16T cells are inside the ±3% band (small mkl +1.32%,
openblas +2.33%, aocl -2.08%; large mkl +0.64%, openblas +0.71%, aocl +0.37%);
no cell exceeds 1.03. The largest 16T move is `small-openblas-16t` at 1.0233.
No cell-level round-total ratio is above 1.03. At the individual-case level,
627 of 3960 case rows exceed ±3% (mostly sub-20 us dispatch-dominated `gemm-small`
c32/f32 rows, plus some `gemm-large` vendor rows); the per-cell totals above
stay within the band.

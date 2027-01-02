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
`frequency_ok=True`; active MHz medians are ~2966–2979 MHz on both arms.
`harvest.py` sums each round's `total_ms` across every regime CSV of an arm
(`run[0-9]*-*.csv`, skipping `*.freq.csv`), so the 12 small cells report the
all-four-regime total (`gemm-small`, `gemm-mid`, `gemm-tall`, `gemm-wide`); the
9 large cells have one regime (`gemm-large`). An earlier harvest reset the
per-round sums on each file and reported only `gemm-wide` for the small cells;
`rows.tsv`, the table and the verdict below are regenerated from the same
committed results with all regimes accumulated.

| cell | job | before ms | after ms | colmat ratio | faer % | vendor % | within 3% |
|---|---:|---:|---:|---:|---:|---:|---|
| `small-mkl-1t` | 10946 | 243.115286 | 243.095070 | 0.9999 (-0.01%) | +0.04% | +0.06% | True |
| `small-mkl-4t` | 10947 | 61.788880 | 61.941080 | 1.0025 (+0.25%) | +0.10% | +0.04% | True |
| `small-mkl-8t` | 10948 | 31.987280 | 32.076975 | 1.0028 (+0.28%) | -0.41% | +0.02% | True |
| `small-mkl-16t` | 10949 | 22.899815 | 23.876277 | 1.0426 (+4.26%) | +0.35% | -0.07% | False |
| `small-openblas-1t` | 10950 | 242.778321 | 243.206236 | 1.0018 (+0.18%) | +0.11% | +0.17% | True |
| `small-openblas-4t` | 10951 | 61.779775 | 61.910704 | 1.0021 (+0.21%) | +0.04% | +0.08% | True |
| `small-openblas-8t` | 10952 | 31.951031 | 32.067052 | 1.0036 (+0.36%) | +0.16% | -0.09% | True |
| `small-openblas-16t` | 10953 | 22.869856 | 23.875395 | 1.0440 (+4.40%) | +0.69% | -0.08% | False |
| `small-aocl-1t` | 10954 | 242.837437 | 242.728460 | 0.9996 (-0.04%) | +0.00% | +1.53% | True |
| `small-aocl-4t` | 10955 | 61.714441 | 61.800441 | 1.0014 (+0.14%) | -0.09% | -0.56% | True |
| `small-aocl-8t` | 10956 | 31.980110 | 32.009800 | 1.0009 (+0.09%) | +0.37% | +0.80% | True |
| `small-aocl-16t` | 10957 | 22.957620 | 23.645441 | 1.0300 (+3.00%) | -0.16% | +0.07% | True |
| `large-mkl-4t` | 10959 | 264.581311 | 264.189628 | 0.9985 (-0.15%) | -0.30% | +0.06% | True |
| `large-mkl-8t` | 10960 | 134.878384 | 134.583275 | 0.9978 (-0.22%) | +0.11% | -2.53% | True |
| `large-mkl-16t` | 10961 | 76.981136 | 77.472647 | 1.0064 (+0.64%) | +0.17% | -0.98% | True |
| `large-openblas-4t` | 10962 | 264.509890 | 264.589736 | 1.0003 (+0.03%) | -0.29% | -0.20% | True |
| `large-openblas-8t` | 10963 | 134.512472 | 135.070815 | 1.0042 (+0.42%) | +0.01% | +0.03% | True |
| `large-openblas-16t` | 10964 | 77.427665 | 77.979765 | 1.0071 (+0.71%) | +0.50% | -2.77% | True |
| `large-aocl-4t` | 10965 | 264.766595 | 264.410663 | 0.9987 (-0.13%) | -0.06% | +0.38% | True |
| `large-aocl-8t` | 10966 | 134.389787 | 134.343488 | 0.9997 (-0.03%) | -0.26% | -0.42% | True |
| `large-aocl-16t` | 10967 | 77.198776 | 77.485909 | 1.0037 (+0.37%) | +0.01% | -1.02% | True |

**16T verdict**: two of the six 16T cells exceed the ±3% band on the all-regime
round total: `small-mkl-16t` +4.26% (ratio 1.0426) and `small-openblas-16t`
+4.40% (ratio 1.0440). `small-aocl-16t` is at +3.00% (2.996%, inside the band
by 0.004 pp). The three large 16T cells remain inside the band
(`large-mkl-16t` +0.64%, `large-openblas-16t` +0.71%, `large-aocl-16t` +0.37%).
The other nine small cells (1T/4T/8T) remain within ±0.4% (−0.04% to +0.36%),
and the 4T/8T large cells within ±0.42%. Per-regime colmat round-total changes
in the three small 16T cells: `gemm-small` +10.03% (mkl), +9.95% (openblas),
+10.03% (aocl); `gemm-mid` +4.57%, +3.79%, +3.60%; `gemm-tall` +0.92%, +3.50%,
−1.77%; `gemm-wide` +1.32%, +2.33%, −2.08%.

At the individual-case level, 627 of 3960 case rows exceed ±3%: by engine colmat
329 (291 above +3%, 38 below −3%), faer 174, lapack-aocl 80, lapack-mkl 25,
lapack-openblas 19; by dtype f32 201, f64 191, c32 125, c64 110 (f64/c64 are
301 of 627). 386 of the 627 have `before_ms` below 20 us; 241 are at or above
20 us. The colmat regressions are not limited to sub-20 us dispatch-dominated
rows: 76 colmat rows above +3% have `before_ms` >= 20 us, including gemm-mid
384³ c64 (+15.0% to +16.1%, ~0.57 -> 0.66 ms) and 768³ f64 (up to +15.7%,
~1.18 -> 1.37 ms) across all three 16T cells, and all six 16T gemm-large f64
1024³ rows (+5.33% to +6.52%, ~2.33 -> 2.47 ms). At 16T the gemm-tall
4096×240×16 f64/c64 colmat rows are −18.54% to +3.27% (positive rows +0.01% to
+3.27%, ~0.070–0.151 ms); the +12% to +15% gemm-tall regressions are at 4T and
8T (`small-openblas-4t` f64 c +12.08%, `small-aocl-4t` f64 c +12.72%,
`small-openblas-4t` f64 f +13.73%, `small-mkl-8t` f64 c +14.46%,
`small-openblas-8t` c64 f +14.86%). The per-cell totals above include these
regressions; the two small 16T cells exceed the band.

# p319.1: colmat-rs #501 before/after rows on evo2

- baseline: `e20d626887797c83243d8979ae690237d29e1b5c` (PR base / merge-base with `main`)
- candidate: `108ba7896200a51473a9b6ea862b96b7f459b1c2` (current PR head; its parent is
  `8922d2fd9bcbc0e425fd159d0e38cdbab5701d03`, the head named in the lead brief before the review
  fix commit)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `49c6a327c34b074d1b63e9d118a642b3a7da287d` (colmat-benchmark
  `eaee674cc7fc5985ce477045188e0dd92e930688` plus the `colmat-501-f` suite declaration only;
  the declaration is archived here as [suite.yaml](suite.yaml))
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off,
  boost=0, governor=performance, 3.0 GHz cap; observer CPUs 8-15; measured CPUs 0-3 (4T) /
  0-7 (8T)
- evo2 work directory: `~/work/p319.1-colmat501/` (raw runs and compare records stay on the
  measuring host; only record rows are copied here)

The candidate head advanced from `8922d2fd` to `108ba789` in the review fix round. The diff
between them changes the `split_column_blocks` rounding (only for shapes whose `m` is not a
multiple of four), adds precondition asserts, hoists the `row_major_tmp` branch without changing
semantics, and adds tests/docs. For every shape measured here the column-block count is identical
under both heads (`512x256` c=2, `1024x512` c=2, `1024` square c=4, `2048x1024` c=2, deep
`4096x256` c=1), so these rows apply to both.

## Grid and two-cell note

fbench binds basis columns `min(m,n)` and target columns `n`, so an `m x n` fixture is an `m x k`
target with `k=n`: `512x256` (M=512, K=256, basis 1 MiB f64 / 2 MiB c64, c=2), `1024x512`
(M=1024, K=512, basis 4 MiB, c=2), `1024` square (M=1024, K=1024, basis 8 MiB, c=4), `2048x1024`
(M=2048, K=1024, basis 16 MiB, c=2), and the deep control `4096x256` (M=4096 >= 4K, basis 8 MiB,
c=1, unchanged row split).

The predecessor colmat-rs#468 campaign's `householder_apply` target cells are the two deep
`4096x256` f64 cells at 4T and 8T (cells 10 and 11 here). #501 does not change the deep row-split
route, so those two cells are the unchanged control; cells 01-09 are the wide/square
(`M < 4K`, basis >= 1 MiB) shapes that take the new two-dimensional split and are the cells that
measure #501 itself.

## Protocol and status

One cell per `sbatch -p bench --exclusive` job; baseline and candidate measured in the same
exclusive allocation with `--reps 5 --aa 4 --prime-ms 250`, two runs per cell. Dry runs
`5427`-`5448` all PASS ([dry-runs.tsv](dry-runs.tsv)); live `afterany` chain `5449`-`5470`
([jobs.tsv](jobs.tsv)). Refused cell-runs were repeated once at the chain tail: dry runs
`5833`-`5837` ([dry-runs-repeats.tsv](dry-runs-repeats.tsv)) and live `5838`-`5842`, then
`7861`-`7862` and `7864` ([jobs-repeats.tsv](jobs-repeats.tsv)).

The evo2 work directory already held this completed campaign (final harvest 2026-12-27T09:50Z);
this slot validated the compare records, manifests and jobcomp entries and recorded them here.
No new Slurm jobs were submitted by this slot.

Accepted runs (all `COMPLETED`, exit `0:0`, compare accepted, `identity_differences: []`, faer
control reproduced the baseline): 01=`5450,5838`; 02=`5451,5452`; 03=`5453,5454`;
04=`7861,7862`; 05=`5457,5458`; 06=`5459,5460`; 07=`5461,5462`; 08=`5463,5464`;
09=`5465,5841`; 10=`5467,5468`; 11=`5469,7864`.

Refused attempts (faer control median did not reproduce the baseline; no compare row):
`5449` (01r1), `5455` and `5456` (04r1/r2), `5466` (09r2), `5470` (11r2), `5839` and `5840`
(04r1/r2 repeats), `5842` (11r2 repeat). All are preserved in [rows.tsv](rows.tsv) with
`status=refused` and the refusal text.

`frequency_below_floor: true` appears in manifests on accepted rows of cells 05-11 (recorded,
not dropped). Measured per-row manifest median MHz spans 2967.5-2996.9 (baseline) and
2968.6-2999.7 (candidate); host EVO-X2, nproc 16 on every row.

## Per-cell results (block variant)

`base_ms` / `head_ms` are the median of the two accepted run medians; the range is the two run
medians (min-max), and CV is the median within-run sample CV across the two runs. Ratio is
`head_ms / base_ms` (>1 means candidate slower). Spread per revision is shown by the run range
and CV; the per-run 20-sample min/median/max and both variants are in [rows.tsv](rows.tsv) and
[summary.json](summary.json). The sequence variant shows the same direction on every cell
(ratios 1.1421, 1.1185, 1.2074, 1.2143, 1.1826, 1.1511, 1.4019, 1.1844, 1.0064, 1.0053, 1.0079
for cells 01-11).

| Cell | Shape | dtype | Threads | Base ms | Base run range | Base CV | Head ms | Head run range | Head CV | Ratio | Runs (jobs) |
|---:|---|---|---:|---:|---|---:|---:|---|---:|---:|---|
| 01 | 512x256 | f64 | 4 | 0.500540 | 0.500540-0.500540 | 0.46% | 0.571392 | 0.570372-0.572412 | 0.85% | 1.1416 | `5450`, `5838` |
| 02 | 512x256 | f64 | 8 | 0.314928 | 0.314031-0.315826 | 1.86% | 0.344229 | 0.341630-0.346829 | 0.86% | 1.0931 | `5451`, `5452` |
| 03 | 512x256 | c64 | 4 | 1.566464 | 1.563146-1.569781 | 0.80% | 1.892981 | 1.892576-1.893386 | 0.36% | 1.2084 | `5453`, `5454` |
| 04 | 512x256 | c64 | 8 | 0.877895 | 0.871412-0.884378 | 1.18% | 1.066432 | 1.061443-1.071422 | 0.88% | 1.2149 | `7861`, `7862` |
| 05 | 1024x512 | f64 | 4 | 3.315189 | 3.315131-3.315246 | 0.21% | 3.934442 | 3.925572-3.943311 | 0.44% | 1.1868 | `5457`, `5458` |
| 06 | 1024x512 | f64 | 8 | 1.935077 | 1.932224-1.937930 | 1.06% | 2.226773 | 2.225550-2.227996 | 0.58% | 1.1507 | `5459`, `5460` |
| 07 | 1024 | f64 | 8 | 6.812899 | 6.795445-6.830354 | 0.92% | 9.590939 | 9.550517-9.631361 | 2.27% | 1.4078 | `5461`, `5462` |
| 08 | 2048x1024 | f64 | 4 | 26.061202 | 26.037404-26.085000 | 0.27% | 30.836732 | 30.820148-30.853316 | 0.19% | 1.1832 | `5463`, `5464` |
| 09 | 2048x1024 | f64 | 8 | 17.372848 | 17.302502-17.443193 | 1.07% | 17.137293 | 17.110804-17.163782 | 0.42% | 0.9865 | `5465`, `5841` |
| 10 | 4096x256 | f64 | 4 | 3.441709 | 3.431197-3.452221 | 0.55% | 3.449474 | 3.446812-3.452137 | 0.54% | 1.0023 | `5467`, `5468` |
| 11 | 4096x256 | f64 | 8 | 1.884548 | 1.872506-1.896590 | 1.18% | 1.886195 | 1.879885-1.892506 | 0.62% | 1.0009 | `5469`, `7864` |

**Reading:** the deep control cells 10/11 (the two `4096x256` f64 cells matching the predecessor
#468 campaign) are unchanged within spread (1.0023x / 1.0009x). The wide/square cells that take
the new two-dimensional split regress in 8 of 9 cells: +9.3% to +40.8% in the block variant
(cells 01-08), with only `2048x1024` f64 8T at 0.9865x. The regression is far outside the
between-run spread and the within-run CV on every affected cell except cell 09.

## Files

- [rows.tsv](rows.tsv): 60 rows (accepted and refused, block and sequence variants) with full
  40-hex candidate/baseline revisions, job id, cell id, run, host, nproc, MHz, per-run medians,
  ratios, 20-sample min/median/max/CV, faer control ratio and refusal text.
- [summary.json](summary.json): per-cell accepted/raw summaries for block and sequence variants.
- [cells.tsv](cells.tsv), [jobs.tsv](jobs.tsv), [jobs-repeats.tsv](jobs-repeats.tsv),
  [dry-runs.tsv](dry-runs.tsv), [dry-runs-repeats.tsv](dry-runs-repeats.tsv): the declared grid,
  live `afterany` chain, repeat jobs and `sbatch --test-only` dry runs.
- [suite.yaml](suite.yaml): the `colmat-501-f` suite declaration used by harness `49c6a327`.
- [run.sbatch](run.sbatch), [submit.py](submit.py), [summarize.py](summarize.py),
  [harvest.py](harvest.py): archived harness scripts for this campaign.

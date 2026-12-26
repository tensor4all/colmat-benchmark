> **Scope note (2026-12-27):** The two revisions compared in the 29-row grid below are the PR-branch head `da138124a6f7144757e1e0ee9d997188c6428f37` and a baseline `64de0de38e1df81060ea2572d83521b9cc865b87` that is **NOT its parent** — `64de0de3` carries four commits `da138124` lacks, among them #455 "eliminate sequential tails in parallel partial reductions" (347 lines in `householder.rs`, `tridiag.rs`, `matmul`). The 4–8 % in `svd_values`/`svd_thin` may therefore be the missing #455, and neither "keep" nor "revert" follows from these rows. The parent-child re-measurement (candidate `25aca7686a814e4ab1158cbc33336e9d3446bce5` vs its parent `240869b2cbe3b69b9d81ae490e42eaedce6ef278`) is recorded in the section below.

## Parent-child isolation comparison (25aca7686a814e4ab1158cbc33336e9d3446bce5 vs 240869b2cbe3b69b9d81ae490e42eaedce6ef278)

- candidate: `25aca7686a814e4ab1158cbc33336e9d3446bce5` (squash merge of colmat-rs #468 on main)
- baseline: `240869b2cbe3b69b9d81ae490e42eaedce6ef278` (its parent; the diff is only `householder.rs`, the changelog, `PATCHSET.md` and the worklog)
- ancestry assertion: `git merge-base 240869b2cbe3b69b9d81ae490e42eaedce6ef278 25aca7686a814e4ab1158cbc33336e9d3446bce5` = `240869b2cbe3b69b9d81ae490e42eaedce6ef278` == baseline; asserted in `submit-25aca768.py` (with the reversed-pair negative control) and again in `run-25aca768.sbatch` before every job, aborting otherwise.
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`); harness: `eaee674cc7fc5985ce477045188e0dd92e930688`; campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off, boost=0, governor=performance, 3.0 GHz cap; measured MHz per row in `rows-25aca768.tsv`
- evo2 work directory: `~/work/468-25aca768/` (results stay on the measuring host; only record rows are copied here)
- grid: 20 cells x 2 runs = 40 `sbatch -p bench --exclusive` perf jobs, each measuring baseline and candidate in the same exclusive allocation with `--reps 5 --aa 4 --prime-ms 250`, observer CPUs `8-15`: `svd_values`, `svd_thin`, `qr_factor`, `qr` at 4T/8T x f64/c64 (16 cells x 2 = 32 jobs), then `householder_apply` at 4T/8T x f64/c64 (4 cells x 2 = 8 jobs).
- dry runs: `4951`–`4990` all PASS (`dry-runs-25aca768.tsv`); live chain `4991`–`5030` (`jobs-25aca768.tsv`), each job `afterany` the previous.
- repeat dry runs / live jobs: `5031`/`5032` (cell 03 run 1) and `5033`/`5034` (cell 03 run 2), chained with `afterany:5030` and `afterany:5032` (`dry-runs-25aca768-repeats.tsv`, `jobs-25aca768-repeats.tsv`).

### Status

- **39 compared rows** in `rows-25aca768.tsv` (39 of 40 cell-runs); every compared row has `identity_differences: []`, and every deciding faer control median reproduced the baseline.
- **Cell 03 run 1** (job `4995`) was refused: faer control median ratio `1.027088` did not reproduce the baseline. Repeated exactly once as job `5032`, which completed (`JobState=COMPLETED`, `ExitCode=0:0`) with faer control median ratio `1.014741` reproducing the baseline; its row is recorded with job id `5032`.
- **Cell 03 run 2** (job `4996`) was refused: faer control median ratio `1.020786`. Repeated exactly once as job `5034`, which also failed (`JobState=FAILED`, `ExitCode=1:0`) with faer control median ratio `1.021260`; recorded as failed with its ratio in `failed-25aca768.tsv`, so this one cell-run has no row.
- `frequency_below_floor: true` appears in the candidate manifest on 20 of the 39 rows (all `c64` `svd_values` 8T, `svd_thin`, `qr_factor` and `qr` runs, plus `householder_apply` f64 4T/8T run 1 and c64 4T/8T both runs); recorded without failing the runs.

### Both runs per cell

Spread is `max(r1, r2) - min(r1, r2)` in ratio units. A cell is marked "slower in both runs" when both run ratios are > 1, and "slower beyond spread in both runs" when `min(r1, r2) - 1 > max(r1, r2) - min(r1, r2)` (the slower bound exceeds 1 by more than the between-run spread). `householder_apply` uses its `block(basis=256,target=256)` variant, as in `rows.tsv`.

| Family | dtype | Threads | Order | Run 1 | Run 1 ratio | Run 2 | Run 2 ratio | Spread (max−min) | Slower in both runs | Slower beyond spread in both runs |
|---|---|---:|---|---|---:|---|---:|---:|---|---|
| `svd_values` | f64 | 4 | f | `4991` (8.80518 → 8.66408 ms) | 0.9844 | `4992` (8.80818 → 8.6953 ms) | 0.9878 | 0.0034 | no | no |
| `svd_values` | f64 | 8 | f | `4993` (8.02912 → 7.92195 ms) | 0.9865 | `4994` (8.04857 → 7.90525 ms) | 0.9819 | 0.0046 | no | no |
| `svd_values` | c64 | 4 | f | `5032` (18.6419 → 18.5115 ms) | 0.9928 | failed (`4996`; repeat `5034`, faer control 1.021260) | — | n/a | n/a | n/a |
| `svd_values` | c64 | 8 | f | `4997` (15.4925 → 15.3306 ms) | 0.9906 | `4998` (15.4961 → 15.3432 ms) | 0.9930 | 0.0023 | no | no |
| `svd_thin` | f64 | 4 | f | `4999` (13.805 → 13.7227 ms) | 0.9964 | `5000` (13.8076 → 13.7359 ms) | 0.9949 | 0.0016 | no | no |
| `svd_thin` | f64 | 8 | f | `5001` (11.3329 → 11.1937 ms) | 0.9875 | `5002` (11.3003 → 11.2183 ms) | 0.9935 | 0.0060 | no | no |
| `svd_thin` | c64 | 4 | f | `5003` (34.9829 → 35.1897 ms) | 1.0065 | `5004` (35.0655 → 34.8888 ms) | 0.9942 | 0.0123 | no | no |
| `svd_thin` | c64 | 8 | f | `5005` (25.4116 → 25.1683 ms) | 0.9920 | `5006` (25.3687 → 25.2319 ms) | 0.9944 | 0.0025 | no | no |
| `qr_factor` | f64 | 4 | f | `5007` (4.92258 → 4.79623 ms) | 0.9718 | `5008` (4.92073 → 4.7898 ms) | 0.9739 | 0.0021 | no | no |
| `qr_factor` | f64 | 8 | f | `5009` (4.0504 → 3.90619 ms) | 0.9631 | `5010` (4.03407 → 3.94252 ms) | 0.9757 | 0.0126 | no | no |
| `qr_factor` | c64 | 4 | f | `5011` (12.7044 → 12.6219 ms) | 0.9932 | `5012` (12.7319 → 12.6326 ms) | 0.9924 | 0.0008 | no | no |
| `qr_factor` | c64 | 8 | f | `5013` (9.3336 → 9.21623 ms) | 0.9877 | `5014` (9.3313 → 9.22112 ms) | 0.9903 | 0.0026 | no | no |
| `qr` | f64 | 4 | f | `5015` (8.96357 → 8.83071 ms) | 0.9852 | `5016` (8.95704 → 8.83445 ms) | 0.9859 | 0.0007 | no | no |
| `qr` | f64 | 8 | f | `5017` (6.4908 → 6.31249 ms) | 0.9728 | `5018` (6.44456 → 6.40888 ms) | 0.9951 | 0.0223 | no | no |
| `qr` | c64 | 4 | f | `5019` (26.8491 → 26.816 ms) | 0.9990 | `5020` (26.8088 → 26.817 ms) | 1.0001 | 0.0011 | no | no |
| `qr` | c64 | 8 | f | `5021` (17.5047 → 17.4256 ms) | 0.9956 | `5022` (17.4587 → 17.3602 ms) | 0.9938 | 0.0018 | no | no |
| `householder_apply` | f64 | 4 | f | `5023` (3.4661 → 3.44324 ms) | 0.9941 | `5024` (3.42837 → 3.45147 ms) | 1.0045 | 0.0104 | no | no |
| `householder_apply` | f64 | 8 | f | `5025` (1.80945 → 1.86425 ms) | 1.0212 | `5026` (1.87162 → 1.90504 ms) | 1.0266 | 0.0054 | yes | yes |
| `householder_apply` | c64 | 4 | f | `5027` (13.1066 → 13.2242 ms) | 1.0071 | `5028` (13.0955 → 13.1776 ms) | 1.0062 | 0.0009 | yes | yes |
| `householder_apply` | c64 | 8 | f | `5029` (7.5093 → 7.60693 ms) | 1.0152 | `5030` (7.4553 → 7.59529 ms) | 1.0191 | 0.0040 | yes | yes |

In this parent-child pair, `svd_values` ratios are 0.982–0.993 and `svd_thin` 0.987–1.007; the three cells slower beyond the two-run spread in both runs are `householder_apply` c64 4T, c64 8T and f64 8T. No keep/revert recommendation is made: the numbers are reported for the lead and the owner to decide.

da138124a6f7144757e1e0ee9d997188c6428f37 — candidate
64de0de38e1df81060ea2572d83521b9cc865b87 — baseline

# p233.2: colmat-rs #468 worklog

The block Householder row-split change directly affects `householder_apply`. Tall QR factorization, explicit QR, and the two SVD modes are downstream guards. GEMM and LU are collateral controls.

The existing fbench adapter binds basis and target widths for tall Householder fixtures. Of the six approved shapes only `4096x256/256` is representable; the other 60 target cells (five shapes × two dtypes × two orders × three budgets) cannot be measured without a different fixture. The harness declares all four tall guard families. The measurement grid caps at 8T; neither the issue #40 scaling curve nor its separate OpenBLAS comparison is part of #468 acceptance.

## Provenance (re-measurement at harness main after PR #373)

- candidate: `da138124a6f7144757e1e0ee9d997188c6428f37` (colmat-rs #468 head; `6d6e727e` is never measured)
- baseline: `64de0de38e1df81060ea2572d83521b9cc865b87` (baseline named by the owner instruction; NOT the parent of `da138124` — see scope note above)
- upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- harness: `eaee674cc7fc5985ce477045188e0dd92e930688` = colmat-benchmark `main` `8237bb8201f196ad799a0f0598a8930057ef8da7` (includes PR #373) plus the two suite declarations (`benchmarks/suites/colmat-468-{c,f}.yaml`) only; no harness code edited
- campaign-toolkit: `764e66540baf6577ccf2da340e620173637961b9`
- host / profile: EVO-X2 (AMD Ryzen AI MAX+ 395), `evo2-zen5-16c-smt-off`, nproc=16, SMT off, boost=0, governor=performance, 3.0 GHz cap
- evo2 work directory: `~/work/468-da138124/` (results stay on the measuring host; only record rows are copied here)

## Submission and dry runs

All 30 cells passed `sbatch --test-only` (dry-run job ids 4434–4463) before any live submission; see `dry-runs.tsv`. They were submitted as one `sbatch -p bench --exclusive` job per cell, chained with `afterany`, jobs 4464–4493 (`jobs.tsv`). Each job measures baseline and candidate in the same exclusive allocation with `--reps 5 --aa 4 --prime-ms 250`; observer CPUs `8-15`.

## Status

Submitted 2026-12-27 01:11 JST (2026-12-26 16:11 UTC). Chain 4464–4493 harvested at 2026-12-27 04:41 JST (2026-12-26 19:41 UTC) from `~/work/468-da138124/logs/` and `/var/log/slurm/jobcomp.log`; repeat job 4852 harvested after its completion.

- **Completed in chain: 25** — jobs 4465, 4468, 4469, 4470–4485, 4487, 4488, 4489, 4491, 4492, 4493 (cells 02, 05–22, 24–26, 28–30), `JobState=COMPLETED` with `ExitCode=0:0` in `jobcomp.log`.
- **Failed in chain: 5** — job 4486 (cell 23) `ExitCode=75:0` (idle gate host busy on cpus 8–15 after 8 attempts, exit 75); jobs 4464 (cell 01), 4466 (cell 03), 4467 (cell 04) and 4490 (cell 27) `ExitCode=1:0` (each has run data but no `compare.json`: `candidate_compare.py` refused because the faer control did not reproduce the baseline).
- **Cancelled: 0.**
- **Repeat of cell 23:** job `4852` (job name `p2332-23`, same `run.sbatch` arguments as cell 23) dry-ran as job `4851`, then submitted 2026-12-27 04:17:54 JST (2026-12-26 19:17:54 UTC) with `--dependency=afterany:4493`, the last pending job of the chain; `JobState=COMPLETED` with `ExitCode=0:0`, 2026-12-27T04:37:46–04:39:20 JST. Its row is recorded with job id `4852`.

Job history read: at 2026-12-27 04:17 JST `squeue` listed 4464 `RUNNING`, 4465–4469 and 4488–4493 `PENDING` (`Dependency`), and 4852 `PENDING` (`Dependency`); `scontrol show job 4464` reported `JobState=RUNNING`, `StartTime=2026-12-27T04:17:20 JST`, `Dependency=(null)`, and `scontrol show job 4465/4469/4488/4493` reported `PENDING` with `afterany:4464`, `afterany:4468`, `afterany:4469`, and `afterany:4492` respectively, making 4493 the chain tail. `scontrol show job 4487` at 04:16 JST reported `RUNNING` since 04:11:59 JST (it completed at 04:17:20 JST). The final read at 04:40 JST showed 4493 and 4852 both left the queue and completed per `jobcomp.log`.

No job was held, released or cancelled by this slot.

### Repeat of cells 01, 03, 04 and 27

On 2026-12-27 05:06 JST (2026-12-26 20:06 UTC) the four failed cells (01, 03, 04, 27) were dry-run with the same `run.sbatch` arguments and submitted once each, chained at the tail of the chain with `afterany` from job `4852`: dry-run jobs `4879`–`4882` all passed, live jobs `4883` (cell 01, `afterany:4852`), `4884` (cell 03, `afterany:4883`), `4885` (cell 04, `afterany:4884`) and `4886` (cell 27, `afterany:4885`). See `jobs.tsv` and `dry-runs.tsv`.

Harvested from `/var/log/slurm/jobcomp.log` and `~/work/468-da138124/logs/`: jobs `4883` (cell 01), `4884` (cell 03) and `4885` (cell 04) `JobState=COMPLETED` with `ExitCode=0:0`; job `4886` (cell 27) `JobState=FAILED` with `ExitCode=1:0` — the repeat still refused: faer control median ratio `1.045255` did not reproduce the baseline (observed colmat fork ratio `1.022` block / `1.024` sequence), no `compare.json`. Cell 27 remains recorded as failed with its ratio.

## Harvested cells

Every completed cell is one row in [rows.tsv](rows.tsv) with the full 40-hex `candidate_rev` (`da138124a6f7144757e1e0ee9d997188c6428f37`) first and `baseline_rev` (`64de0de38e1df81060ea2572d83521b9cc865b87`) second, host, candidate-manifest median MHz, nproc, thread count, colmat baseline/candidate medians (ms) and the rotation-averaged `candidate_over_baseline` ratio. Guard families (`qr_factor`, `qr`, `svd_thin`, `svd_values`) are present at 4T and 8T as their own rows. All 29 completed rows have `identity_differences: []`; every deciding faer control median reproduced the baseline (cell 25/job 4488 had 1 of 2 deciding control variants outside its own range, median ratio 0.985 reproduces; cell 11/job 4474 had its non-deciding api-inclusive control outside range). `householder_apply` emits two primary rows per cell, `block(basis=256,target=256)` and `sequence(basis=256,target=256)`; `rows.tsv` and the table below record the `block` variant for every `householder_apply` cell and the table's `faer control ratio` for those cells is that variant's ratio (0.968× for cell 05/job 4468 and 0.948× for cell 25/job 4488), not the deciding control: the deciding control is the median over both variants; for cell 25 the recorded block ratio 0.948× is outside its own range and the deciding median ratio is 0.985, which reproduces the baseline. The full compare records stay on evo2.

Cells 05, 06, 09, 10, 13, 14, 17, 18, 22, 29 and 30 completed with `frequency_below_floor: true` in the candidate manifest (recorded without failing the run); their rows are reported as recorded.

| Cell | Job | Family | Shape | dtype | Threads | Order | Host | nproc | MHz | colmat baseline → candidate (ms) | candidate/baseline | faer control ratio (block variant for householder_apply) |
|---|---:|---|---|---|---:|---|---|---:|---:|---|---:|---:|
| 02 | 4465 | `householder_apply` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2983.2605 | 3.57625 → 3.59018 | 1.009× | 0.990× |
| 05† | 4468 | `householder_apply` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2976.446 | 13.2039 → 13.1561 | 0.989× | 0.968× |
| 06† | 4469 | `householder_apply` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2979.566 | 7.52534 → 7.59224 | 1.009× | 0.999× |
| 07 | 4470 | `qr_factor` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2970.264 | 4.80114 → 4.93978 | 1.029× | 0.996× |
| 08 | 4471 | `qr_factor` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2977.261 | 3.95678 → 4.07621 | 1.030× | 0.994× |
| 09† | 4472 | `qr_factor` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2966.679 | 12.6158 → 12.42 | 0.985× | 1.010× |
| 10† | 4473 | `qr_factor` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2972.512 | 9.26484 → 8.99274 | 0.969× | 1.005× |
| 11 | 4474 | `qr` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2979.879 | 8.84681 → 8.97088 | 1.013× | 1.002× |
| 12 | 4475 | `qr` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2981.775 | 6.36914 → 6.49102 | 1.019× | 0.997× |
| 13† | 4476 | `qr` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2970.281 | 26.8087 → 26.595 | 0.991× | 1.005× |
| 14† | 4477 | `qr` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2975.8145 | 17.4239 → 17.1887 | 0.985× | 1.008× |
| 15 | 4478 | `svd_thin` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2981.2695 | 13.7855 → 14.3462 | 1.041× | 1.000× |
| 16 | 4479 | `svd_thin` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2991.642 | 11.2751 → 11.8762 | 1.053× | 0.997× |
| 17† | 4480 | `svd_thin` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2968.282 | 34.8624 → 35.9037 | 1.030× | 1.000× |
| 18† | 4481 | `svd_thin` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2983.564 | 25.2327 → 26.1739 | 1.038× | 0.997× |
| 19 | 4482 | `svd_values` | 4096x256 | f64 | 4 | f | EVO-X2 | 16 | 2972.3955 | 8.7101 → 9.34676 | 1.073× | 1.002× |
| 20 | 4483 | `svd_values` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2984.8455 | 7.97069 → 8.58806 | 1.079× | 1.003× |
| 21 | 4484 | `svd_values` | 4096x256 | c64 | 4 | f | EVO-X2 | 16 | 2977.304 | 18.5171 → 19.3511 | 1.045× | 1.007× |
| 22† | 4485 | `svd_values` | 4096x256 | c64 | 8 | f | EVO-X2 | 16 | 2989.013 | 15.3556 → 16.1644 | 1.053× | 1.005× |
| 23 | 4852 | `gemm` | 2048 | f64 | 8 | f | EVO-X2 | 16 | 2969.8565 | 25.8411 → 25.7982 | 0.997× | 1.005× |
| 24 | 4487 | `lu` | 1024 | f64 | 4 | f | EVO-X2 | 16 | 2978.9285 | 3.73105 → 3.73314 | 1.001× | 0.991× |
| 25 | 4488 | `householder_apply` | 4096x256 | f64 | 1 | c | EVO-X2 | 16 | 2974.1165 | 13.4209 → 13.6665 | 1.018× | 0.948× |
| 26 | 4489 | `householder_apply` | 4096x256 | f64 | 4 | c | EVO-X2 | 16 | 2986.3605 | 3.71558 → 3.7472 | 1.009× | 1.007× |
| 28 | 4491 | `householder_apply` | 4096x256 | c64 | 1 | c | EVO-X2 | 16 | 2969.773 | 49.2162 → 49.2133 | 1.000× | 1.001× |
| 29† | 4492 | `householder_apply` | 4096x256 | c64 | 4 | c | EVO-X2 | 16 | 2979.215 | 13.8254 → 13.7255 | 0.993× | 1.000× |
| 30† | 4493 | `householder_apply` | 4096x256 | c64 | 8 | c | EVO-X2 | 16 | 2989.2645 | 9.07608 → 9.03268 | 1.000× | 0.994× |
| 01 | 4883 | `householder_apply` | 4096x256 | f64 | 1 | f | EVO-X2 | 16 | 2969.2695 | 13.1307 → 12.8672 | 0.984× | 0.991× |
| 03 | 4884 | `householder_apply` | 4096x256 | f64 | 8 | f | EVO-X2 | 16 | 2995.1245 | 1.85439 → 1.89799 | 1.017× | 1.009× |
| 04 | 4885 | `householder_apply` | 4096x256 | c64 | 1 | f | EVO-X2 | 16 | 2978.7655 | 48.7535 → 48.7124 | 0.996× | 0.998× |

`†` `frequency_below_floor: true` in the candidate manifest (the 11 cells listed in prose above), reported as recorded.

## Missing cells

A cell that did not complete gets no row. The 1 missing cell is:

| Cell | Job | Family | Shape | dtype | Threads | Regime | Order | State | Record |
|---|---:|---|---|---|---:|---|---|---|---|
| 27 | 4490; repeat 4886 | `householder_apply` | 4096x256 | f64 | 8 | target | c | FAILED | job 4490 jobcomp: ExitCode=1:0; repeat job 4886 jobcomp: ExitCode=1:0; candidate_compare refused on both: faer control median ratio 1.051621 (4490) and 1.045255 (4886) did not reproduce baseline; observed colmat fork ratio 1.0224769 (block) / 1.0238716 (sequence) in repeat 4886; no compare.json |

Cells 01, 03 and 04 originally failed in jobs 4464, 4466 and 4467, but their repeats 4883, 4884 and 4885 completed and are recorded as the cell 01, 03 and 04 rows. Cell 23's original job 4486 failed with exit 75, but its repeat job 4852 completed and is recorded as the cell 23 row.

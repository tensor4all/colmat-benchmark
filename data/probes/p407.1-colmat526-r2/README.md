# p407.1 round 2: colmat-rs#526 kernel placement probe (evo2, jobs 10550-10554)

Before = `f68171c40eda11a96d2d7d3d09316b02f68f1e09` (colmat-rs base before #526).
After = `f2080915623229efbdf1f675f59270ed54d3441a` (colmat-rs#526 head).
Upstream faer = `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`).
tlinalg-rs = `08799fcc4eb596b53044b76cc893954756ed54a2`.
Harness fbench = `0a2ce8f9a4b24de0b2d2311f3b842d6129b9c4e1`.
Harness tlbench = `339e80b8841042463b4876c3ffdcf0bb6d5c1d3b`.
Campaign toolkit = `4d1ddd57e37a5748c0761515bbd9e92e73308748`.
Rustc = 1.100.0 (0ef1bc386 2026-11-09), lld from the same toolchain.

Purpose: test whether the kernel placement (address mod 64) explains the earlier
tlinalg-bench before/after difference, by building both colmat revisions with the same
tlinalg-rs revision and shuffling the link layout across runs, and by measuring the
colmat-rs#526 c64 1T `qr_factor` cells in fbench.

## Host and profile

- Host EVO-X2 (AMD Ryzen AI MAX+ 395), profile `evo2-zen5-16c-smt-off`, nproc 16, SMT off,
  boost 0, governor `performance`, EPP `performance`, 3.0 GHz cap (`scaling_max_freq`
  3000000 kHz). Slurm partition `perf`, `--exclusive -c 16`, `-N 1 -n 1`, nice 13000-14500.
- fbench runs measure 1T on CPU 0 with observer CPUs 8-15; all 24 fbench run directories
  record `allocation_ok=True` (recorded CPU set `0`). tlbench runs measure 1T on CPU 8
  with observer CPUs 0-7 (no affinity sidecar in this harness; the recorded CPU set is `8`).
- Clock: all 36 run directories report `frequency_below_floor=False` with zero below-floor
  samples. Run median MHz: fbench 2971.4-2979.1 MHz (minimum sample 2961.6 MHz); tlbench
  2981.6-2984.3 MHz (minimum sample 2973.5 MHz).

## Jobs and states

See [jobs.tsv](jobs.tsv) for the job records; all five jobs are COMPLETED with exit 0:0.

| Job | Name | State | ExitCode | RunTime | Nice | SubmitTime |
|---:|---|---|---|---:|---:|---|
| 10550 | A-p407.1-526-build-before | COMPLETED | 0:0 | 00:07:07 | 13000 | 2026-12-31T22:37:06 |
| 10551 | A-p407.1-526-build-after | COMPLETED | 0:0 | 00:09:31 | 14500 | 2026-12-31T22:37:06 |
| 10552 | A-p407.1-526-fb-512x64 | COMPLETED | 0:0 | 00:18:26 | 14000 | 2026-12-31T22:37:06 |
| 10553 | A-p407.1-526-fb-4096x256 | COMPLETED | 0:0 | 00:22:32 | 14000 | 2026-12-31T22:37:06 |
| 10554 | A-p407.1-526-tl-512x64 | COMPLETED | 0:0 | 00:09:49 | 14500 | 2026-12-31T22:37:06 |

- 10550/10551 build the before/after fbench and tlbench binaries and record the link-time
  `kb0`/`kb1` addresses and their mod 64 (`placement_build.tsv`, `build/`), plus the
  path-count instrumentation (`path_counts_fbench.tsv`, `path_counts_tlinalg.tsv`).
- 10552 runs fbench 512x64, 10553 runs fbench 4096x256, 10554 runs tlbench 512x64.
- All three cell jobs ran 12 ABBA runs each (3 rounds x 4 slots) with rc=0; the harvested
  outputs contain all 36 expected run labels, `missing=[]`.

## Protocol and criteria

- fbench (`p407-526-1t`): cells `target/qr_factor/512x64/c64/f/1` and
  `target/qr_factor/4096x256/c64/f/1` (compact `qr_in_place` whole call, default `QrParams`),
  1T, engines `colmat`, `faer`, `lapack-openblas`, vendor OpenBLAS 0.3.32 static
  (Cooperlake, 8 procs), `--reps 5 --aa 3 --prime-ms 250`.
- tlbench (`tlinalg-scaling`): cell `householder-scaling/householder_factor/512x64/c64/-/1`,
  1T, engine `faer-1lane` (`faer-pool` is skipped at 1T), `--reps 5 --aa 2 --prime-ms 1250`.
  tlinalg-rs is fixed at `08799fcc4eb596b53044b76cc893954756ed54a2` for both arms; only the
  linked colmat revision changes.
- ABBA 3 rounds per cell: per round slots 1 and 4 are before, slots 2 and 3 are after,
  giving 6 before + 6 after run directories per cell and 18 AA samples per arm/engine in
  fbench (12 in tlbench).
- Link placement is varied across runs by `P407_SHUFFLE_SEED` 1-6 (two links per seed, one
  before and one after). The recorded `kb0`/`kb1` addresses and mod 64 are in
  [links.tsv](links.tsv) and [placement_build.tsv](placement_build.tsv).
- Criteria: a clean result requires all five jobs COMPLETED exit 0:0, all 36 labels present
  (`missing=[]`), no frequency below floor, the fbench A/A controls (`faer`,
  `lapack-openblas`) near ratio 1.0, and a placement effect read from the recorded `kb0`
  address mod 64 (48 vs other) rather than from the arm alone.

## Results

### fbench colmat-rs#526 rows (c64, F order, 1T, median over 18 AA samples)

| Shape | Engine | Before (ms) | After (ms) | After/Before |
|---|---|---:|---:|---:|
| 512x64 | colmat | 0.484790 | 0.485540 | 1.0015 |
| 512x64 | faer | 0.578772 | 0.579686 | 1.0016 |
| 512x64 | lapack-openblas | 0.565972 | 0.567112 | 1.0020 |
| 4096x256 | colmat | 33.120850 | 33.069728 | 0.9985 |
| 4096x256 | faer | 35.027502 | 35.070260 | 1.0012 |
| 4096x256 | lapack-openblas | 52.454894 | 52.536571 | 1.0016 |

The colmat rows are unchanged within 0.2% in both shapes; the A/A controls are also within
0.2%.

### tlbench 512x64 householder_factor (c64, 1T, `faer-1lane`)

| Arm | kb0 mod 64 | Links | Samples | Median (ms) | Min (ms) | Max (ms) |
|---|---|---:|---:|---:|---:|---:|
| before | 48 | 2 | 4 | 0.414542 | 0.413677 | 0.415627 |
| before | other | 4 | 8 | 0.398887 | 0.398018 | 0.400117 |
| after | 48 | 2 | 4 | 0.388453 | 0.386428 | 0.388938 |
| after | other | 4 | 8 | 0.388263 | 0.386878 | 0.389148 |

- Before #526, the kernel at 48 mod 64 costs ~4%: ratio 0.414542 / 0.398887 = 1.0392.
- After #526, the kernel at 48 mod 64 costs nothing: ratio 0.388453 / 0.388263 = 1.0005.
- Overall arm medians are 0.399303 ms before and 0.388398 ms after (ratio 0.9727); the
  before arm has 2 of its 6 links at 48 mod 64, while the after arm has 2 of 6 there and
  none of the 12 after samples is slowed. Comparing only non-48 links gives 0.398887 ->
  0.388263 ms (ratio 0.9733).

## Job 10417 nm table (p398.1)

[p3981-nm-table.tsv](p3981-nm-table.tsv) is the nm table of the ten link records of job
10417 in the 10416-10418 set (five before and five after links).

- The five "links" of job 10417 were ONE binary per arm: all five before links have
  identical sha256 `a3388e19c6b6dfae1a163eec9bf17233ecb787f974b2d3de96f36f66d3fc0491`
  and all five after links have identical sha256
  `4f0521d03c453c3ff4c06f29cfd7c969bb86f161bc06e3ff5d9acab6d6bb0b4e`; relinking restored
  the same binary.
- The executed copy of the complex rank-one kernel symbol is the tlinalg crate
  monomorphisation `kb0` (`Conj::No`): `5076abab` `0x593ce0` = 32 mod 64 before,
  `08799fcc` `0x57d430` = 48 mod 64 after. The `tlinalg_bench` copy the link TSV recorded
  was `0x53b400` = 0 mod 64 before / `0x3530b0` = 48 mod 64 after.
- So the +4.5-5.1% loss is one fixed binary pair (32 vs 48 mod 64), not five placements.
- Round 2 confirms the mechanism: the kernel at 48 mod 64 costs ~4% before colmat-rs#526
  and nothing after it.

## Files

- [rows.tsv](rows.tsv) / [rows.csv](rows.csv): 240 rows (fbench 216 = 24 runs x 3 engines x
  3 AA samples; tlbench 24 = 12 runs x 1 engine x 2 AA samples).
- [summary.tsv](summary.tsv) / [summary.json](summary.json): 14 summary groups (12 fbench
  shape x arm x engine groups with n=18, 2 tlbench arm groups with n=12) plus the 36 links.
- [links.tsv](links.tsv): 36 link records with binary sha256 and `kb0`/`kb1` addresses and
  mod 64. [placement_build.tsv](placement_build.tsv): build-time placement records.
- [path_counts_fbench.tsv](path_counts_fbench.tsv),
  [path_counts_tlinalg.tsv](path_counts_tlinalg.tsv): path-count instrumentation from the
  after build.
- [p3981-nm-table.tsv](p3981-nm-table.tsv): nm table for job 10417 (see above).
- [harvest.py](harvest.py): re-derives the rows, summary, links and path counts from the
  raw run directories under `runs/`; `missing=[]` was checked against the 36 expected
  round/slot labels.
- `runs/`: the 36 raw run directories verbatim (`harness-fbench`, `harness-tl-before`,
  `harness-tl-after` subtrees).
- `logs/`, `dry/`, `dry-runs.tsv`, `build/`, `links/`, `placement/`, `run.sbatch`,
  `submit.py`, `jobs.submit.tsv`, `p407-526-1t.yaml`: raw job records, build records and
  probe configuration verbatim.

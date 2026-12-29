# p33.15: evo2 T1, paired T1c and T3 probe rows (#269)

Status: **partial / blocked for T1 widths 2, 4 and 16**; T1c and T3 complete.
All accepted rows were recorded on `EVO-X2` under `evo2-zen5-16c-smt-off` with Slurm
isolation (`--exclusive`, one cell per job). The campaign checkout and raw run trees live
under `/home/shinaoka/work/p33.15-probes/` on evo2, never in a worker slot.

## Pinned revisions

- Harness (colmat-benchmark): `06864a229ad8798a8628b42815a956bda73b31e7`
- Measured colmat fork: `ab8af9df84e730a7fffcbe39fb53e5db096a528d`
- Upstream faer: `0539947ffb757a739d7e703a7d2fa0c792a909c1` (`faer-v0.24.4`)
- campaign-toolkit: `4d1ddd57e37a5748c0761515bbd9e92e73308748`
- Paired threadteam-rs:
  - before #114: `8bd203a2b5f69748a4534e4265b0c4d3e1c2e512`
  - after #114: `1e106ff3fdb71b77494e213691e369ec552cd225`

Binaries (SHA-256; also in `build-manifest.txt`):

- `probe_t1`: `1e264ad373346962e4f35ad8ab5fd5435aff18eb7eb0b63a9aa9559033b8e183`
- `tune_gemm`: `bada781185b664b54ed0dccec7fc2e54ddf8e8a437538fe293dc2e2a90d4c926`
- `probe_t1c` before: `ab4ffdbfca6989edbddba2ebc204d61e6dd81fe37a07cf87ca12a8f4a9f3f8f6`
- `probe_t1c` after: `06ce4fe64f7962475272df32e771ea27cd77132dd038df5287eecdb8bc753440`

The paired `probe_t1c` binaries were built from the harness's `probe_t1c` source against the
same colmat/upstream checkouts with threadteam at the two commits. Only the `Cargo.toml`
package version metadata in the build copy was changed `0.7.0 -> 0.7.3` so the pinned colmat
requirement (`threadteam ^0.7.3`) resolves; the Rust sources are the commits above.

## Host and method

- `EVO-X2`, AMD Ryzen AI MAX+ 395 (Zen 5), 16 logical CPUs, SMT off, 1 NUMA node, L3 domains
  `0-7` and `8-15` (32 MiB each), governor `performance`, boost `0`, scaling max 3000000 kHz.
- `rustc 1.100.0`, default compiler target (`target-cpu=default`, no `-C target-cpu=native`).
- Build job `9010` built `probe_t1`/`tune_gemm` in the clean checkout and the two `probe_t1c`
  binaries in hardlinked build-harness copies. First build job `8995` failed after both T1c
  builds because the copy path used the wrong target-directory suffix; its cells were canceled
  and resubmitted after build `9010` (see `jobs.tsv`).
- Dry runs (`dry-runs.tsv`): all 9 planned cells passed `t1.sbatch --dry-run`,
  `t1c.sbatch --dry-run` and `t3.sbatch --dry-run` with the pinned toolkit before live
  submission.
- Job chain: build `9010` as parent (`afterok` on every cell), cells chained `afterany`.
  Accepted jobs: `9011` (T1 w1), `9014` (T1 w8), `9015`/`9016`/`9017` (T1c w2/w4/w8 paired),
  `9018` (T3 sweep). `9019` was canceled and `9066` (T1 w16) was canceled after remaining
  pending behind another worker's job for the whole turn.
- Each accepted row's host, nproc, MHz evidence, job id and binary hash are in `rows.tsv`.

## Accepted rows

- `records/T1-team-sync.jsonl`: T1 widths **1 and 8** (3 candidates each, 6 records), jobs
  `9011` and `9014`. `analysis/t1-sync.txt` / `.json`.
- `records/T1c-team-contention-before.jsonl` and `...-after.jsonl`: T1c widths 2, 4, 8 and
  both contention modes (`shared-1x`, `oversub-2x`), 6 records per arm (12 records), jobs
  `9015`-`9017`. `analysis/t1c-paired.txt` / `.json`.
- `records/T3-width-choice.jsonl`: T3 forced-width sweep, 176 declared cells / 440
  candidate records, job `9018` (one `--exclusive` sweep job; the producer has no per-shape
  cell filter). Converted from the legacy `colmat-tune/1` run directory with
  `scripts/probe_record.py read --class T3`; `slurm_job_id` `9018` was added to each record
  when collecting evidence (the legacy producer does not emit it). `analysis/t3-regret.txt` /
  `.json`.

## Result summaries

### T1 team sync (widths 1 and 8 only)

`t1-sync` (ns, 5 sets, median of samples; MHz peak-min/mean from the accepted window):

| width | candidate | median | spread | peak min MHz | peak mean MHz |
| ---: | --- | ---: | ---: | ---: | ---: |
| 1 | team-create | 6.88 us | 3.7% | 2987.521 | 2988.72 |
| 1 | empty-dispatch | 70 ns | 0.0% | 2987.521 | 2988.72 |
| 1 | barrier | 30 ns | 0.0% | 2987.521 | 2988.72 |
| 8 | team-create | 138.12 us | 12.5% | 2920.055 | 2945.35 |
| 8 | empty-dispatch | 650 ns | 9.1% | 2920.055 | 2945.35 |
| 8 | barrier | 379 ns | 7.9% | 2920.055 | 2945.35 |

### T1c paired contention (before `8bd203a` -> after `1e106ff`)

All 6 cells matched; `probe_analyze_tm.py t1c-paired` reports 0 improved / 0 regressed /
6 flat under `pair_feature_arms_v1` because the ranges overlap. The #102 case is visible in
the 8T `oversub-2x` rep medians:

- before: 7.99, 9.00, 9.00, 9.00, 12.00 ms (all 5 sets slow);
- after: 9.01, 12.00, 0.67, 12.00, 5.99 ms (one fast set, four still 6-12 ms; range overlap
  means not decisive).
- 2T/4T cells are 300-480 ns on both arms (flat); 8T `shared-1x` is 670 ns before / 680 ns
  after.

### T3 width-choice regret

176 cells, 440 records; `t3-regret` reports median regret 1.000x, max 1.375x, 7 decisive
regret cells. Worst cell: `32x32x32` row-major @8T (chosen 8T, best 1T, 1.375x). By shape
group: `square-small` max 1.375x, `square-cliff` max 1.000x, `skinny-m` max 1.012x,
`skinny-n` max 1.003x.

The T3 manifest records a frequency warning (job completed; manifest `frequency.ok=false`):
width 1 is `ok` (min 2948.6 MHz), while widths 2/4/8 are `below_min_freq` (min 2000.0 MHz;
width 8 median 2000.0 MHz) because the legacy sampler samples all CPUs of the row while
narrower forced-width candidates run. This is carried in `logs/t3-manifest.json` and not
hidden.

## Blocked / not accepted

- **T1 width 2 and width 4**: 12 attempts (jobs `9012`, `9013`, `9039`, `9040`, `9047`-`9056`
  and later canceled retries) all failed `probe_runner`'s active-core frequency floor check:
  `freq_active_peak_min_khz=2000000` on worker CPUs (CPU1 for 2T; CPU1/CPU2 for 4T) while the
  leader CPU was ~2.98 GHz. The attempts are retained under
  `~/work/p33.15-probes/results/t1-w{2,4}*`; no records were promoted.
- **T1 width 16**: job `9066` was canceled after remaining pending behind another worker's
  2-hour `cell.sbatch` job (`9065`); no T1 width 16 row is claimed here.
- **T1 width 1 and 8 are accepted only**; this is a partial T1 grid, not the full five-width
  grid.
- T3 strict native `colmat-probe/1` validation of the converted JSONL is not applicable
  because the legacy run carries no per-record frequency block and the manifest records the
  below-floor warning above; the legacy run directory validates with
  `scripts/probe_record.py validate results/t3 --class T3` on evo2 (440 records). T1/T1c
  native JSONL files validate with `scripts/probe_record.py validate --strict-sha`.

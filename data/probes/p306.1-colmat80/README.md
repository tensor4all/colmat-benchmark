273503a6915e2e4e1c21dd1831b9cabb3df5716f

# p306.1: colmat-rs#80 Team32 ohtaka probe scripts, dry-run record and production harvest

> The ohtaka dry-run smoke record (job `3285453`, `--smoke`, `timing: null`) and the production
> sbatch/submit scripts were committed first. The 3-job real chain `3286645`–`3286647` completed
> on 2026-12-27 and its 18 timed cells are harvested below and in [rows.tsv](rows.tsv).

## Pin and provenance

- Measured library (`tensor4all/colmat-rs` `origin/main` at 2026-12-26):
  `273503a6915e2e4e1c21dd1831b9cabb3df5716f`
- Build profile: `cargo build --release --offline`, default features, `RUSTUP_TOOLCHAIN=1.96.0`,
  no `RUSTFLAGS`, no `target-cpu=native`, lock seeded from `colmat-rs/Cargo.lock`.
- Cross-check tolerance (unchanged from `data/probes/p287.1-colmat80/harness/smoke.py:32`):
  `diff <= 5e-10 * max(|got|, |ref|, 1e-300)`.

## Ohtaka dry-run record (job 3285453)

The dry run ran on ISSP System B (`ohtaka`) in interactive queue `i8cpu` before any production
submission:

| JobID | JobName | Partition | State | ExitCode | Elapsed | Node-hours | AllocNodes | AllocCPUS | NodeList | Start (JST) | End (JST) |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| `3285453` | `p306.1-dryrun` | `i8cpu` | `COMPLETED` | `0:0` | `00:02:20` | `~0.039` | `1` | `128` | `c15u06n1` | `2026-12-26T21:12:39` | `2026-12-26T21:14:59` |
| `3285453.batch` | `batch` | | `COMPLETED` | `0:0` | `00:02:20` | | `1` | `128` | `c15u06n1` | `2026-12-26T21:12:39` | `2026-12-26T21:14:59` |
| `3285453.0` | `pfaffian-colmat-probe` | | `COMPLETED` | `0:0` | `00:00:00` | | `1` | `1` | `c15u06n1` | `2026-12-26T21:14:59` | `2026-12-26T21:14:59` |

Summary of the recorded dry-run output (`manifest.json`, `records.jsonl`, `validation.json`, copied
from `/home/k0156/k015600/work/p306.1/dry-run/20261226T121459Z-dry-run-j3285453/`):

- Host: `c15u06n1` (`AMD EPYC 7702 64-Core Processor`, `nproc=128`, `profile=ohtaka-cpu`,
  `placement=allocated`).
- Probe binary SHA-256: `9d6c32be0fee1d8ddf7a55b4c0922a2853c34144814ae2faabd4a62704029e1a`.
- Matrices manifest SHA-256: `7e572d0ac326af6be1a14b684b03fa9486cb8192c603b836f1230b4d8aa439bc`.
- Smoke cell: `n=128`, `dtype=f64`, `Seq` (1T, `srun --ntasks=1 --cpus-per-task=1 --exact`),
  `cpus_allowed="0"`, `affinity_ok=true`, `runtime_lane="pulp::x86::v3::V3"`, `f64_lanes=4`,
  `c64_lanes=2`, `smoke=true`, `timing=null` (`wall_seconds=0.223606`).
- Validation (`validation.json`): `"ok": true`, `"errors": []`.

## Production job layout (18 cells, one cell class per job)

`submit.sh real` submits three separate `--exclusive` `F1cpu` jobs (`-N 1 -n 1 -c 128 -t 24:00:00`),
chained with `--dependency=afterany:<prev job id>` (never `afterok`). Running all classes in one
job is disallowed.

| Order | Cell class | Threads | Expected CPUs | Cells | Count | Dependency |
|---:|---|---:|---|---|---:|---|
| 1 | `Seq` | `1T` | `0` | `n in {128, 256, 512, 1024}` × `{f64, c64}` | 8 | none |
| 2 | `Team8` | `8T` | `0-7` | `n in {128, 256, 512, 1024}` × `{f64, c64}` | 8 | `afterany:<Seq job id>` |
| 3 | `Team32` | `32T` | `0-31` | `n in {512, 1024}` × `{f64}` | 2 | `afterany:<Team8 job id>` |

Total: **18 cells**. Estimated real-run consumption across all three jobs is **~0.15–0.25 node-h**
(well under the 2 node-hour budget on ohtaka).

## Production run harvest (jobs 3286645–3286647)

The chain `3286645` (Seq) → `3286646` (Team8) → `3286647` (Team32) was submitted on
2026-12-27 08:50 JST with `-p F1cpu -N 1 -n 1 -c 128 --exclusive` and `afterany` dependencies.
All three jobs finished `COMPLETED` with exit code `0:0`. All 18 cells have `status=ok`,
`affinity_ok=true`, per-job `validation.json` `ok=true` (`errors: []`), and every Team8/Team32
Pfaffian value matches its Seq reference within `rtol=5e-10` (max abs diff `0.0`).

| JobID | JobName | Partition | State | ExitCode | Elapsed | Node-hours | AllocNodes | AllocCPUS | NodeList | Start (JST) | End (JST) |
|---|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| `3286645` | `p306.1-colmat80-Seq` | `F1cpu` | `COMPLETED` | `0:0` | `00:03:41` | 0.0614 | 1 | 128 | `c20u10n4` | `2026-12-27T08:50:56` | `2026-12-27T08:54:37` |
| `3286646` | `p306.1-colmat80-Team8` | `F1cpu` | `COMPLETED` | `0:0` | `00:03:58` | 0.0661 | 1 | 128 | `c13u12n1` | `2026-12-27T08:54:46` | `2026-12-27T08:58:44` |
| `3286647` | `p306.1-colmat80-Team32` | `F1cpu` | `COMPLETED` | `0:0` | `00:05:35` | 0.0931 | 1 | 128 | `c13u12n1` | `2026-12-27T08:59:09` | `2026-12-27T09:04:44` |

Total elapsed: 794 s; total node-hours: **0.2206** (elapsed × 1 node per job). Every host was an
`AMD EPYC 7702 64-Core Processor` (`nproc=128`, `profile=ohtaka-cpu`, `placement=allocated`) and
every cell ran on runtime lane `pulp::x86::v3::V3` (`f64_lanes=4`, `c64_lanes=2`). The run group is
`~/work/p306.1/results/20261226T235049Z/` on ohtaka.

Production provenance (committed under `production/`):

- Harness commit: `7a4ab9f96d18fb72d9384c425d8b42551fa08924` (the `colmat-benchmark` checkout on
  ohtaka at submission; its working tree also carried uncommitted edits to `ohtaka-team32.sbatch`
  and `submit.sh` reducing the wall-time limits to 20 min for Seq/Team8 and 15 min for Team32; the
  scripts committed in this directory are the branch versions with 24 h limits).
- Probe binary SHA-256 (from each job's `manifest.json`, identical for all three jobs and matching
  the binary on ohtaka): `9d6c32be0fee1d8ddf7a55b4c0922a2853c34144814ae2faabd4a62704029e1a`
  — Seq (job `3286645`), Team8 (job `3286646`), Team32 (job `3286647`).
- Production records copied verbatim from the ohtaka run group:
  `production/Seq-j3286645/{manifest.json,records.jsonl,validation.json}`,
  `production/Team8-j3286646/{manifest.json,records.jsonl,validation.json,cross_checks.json}`,
  `production/Team32-j3286647/{manifest.json,records.jsonl,validation.json,cross_checks.json}`.
  The raw per-cell `.out`/`.err`/`.affinity` files are not copied; `records.jsonl` carries the same
  cell values, affinity and timing fields.

Frequency, boost and governor were not sampled or recorded by this probe: `rows.tsv` has an `mhz`
column and `jobs.tsv` has `mhz`, `cpufreq_boost` and `governor` columns, all with the explicit
value `unrecorded` for every row/job. No nominal clock or later-measured clock is substituted. On
the `ohtaka-cpu` profile boost and governor cannot be read on the compute node (the node exposes no
`cpufreq` sysfs) and are unrecorded, and the profile declares the host frequency not observable
(`docs/timing-policy.md`, `benchmarks/profiles.yaml`).

`vs Seq` is the Team median divided by the Seq median at the same `n` and dtype (lower is faster).
These ratios are cross-node: Seq (job `3286645`) ran on `c20u10n4`, while Team8 (job `3286646`)
and Team32 (job `3286647`) ran on `c13u12n1`.

L3 locality: `ohtaka-cpu` has 4-CPU L3 domains (16 MiB per 4-core CCX), so rows above 1T are not
L3-local; the 8T Team8 rows span 2 L3 domains and the 32T Team32 rows span 8
(`benchmarks/profiles.yaml`).

| Cell class | Threads | Job | n | dtype | CPUs | Median (ms) | q25–q75 (ms) | vs Seq | Pfaffian (re, im) |
|---|---:|---|---:|---|---|---:|---:|---:|---|
| `Seq` | 1T | `3286645` | 128 | `f64` | `0` | 0.113001 | 0.112868–0.113048 | 1.000 | 4.69469e-11, 0 |
| `Seq` | 1T | `3286645` | 128 | `c64` | `0` | 0.224054 | 0.223988–0.224425 | 1.000 | -0.10303, 0.1828 |
| `Seq` | 1T | `3286645` | 256 | `f64` | `0` | 0.773934 | 0.773610–0.774401 | 1.000 | 2.10457e-21, 0 |
| `Seq` | 1T | `3286645` | 256 | `c64` | `0` | 1.439212 | 1.438184–1.440967 | 1.000 | 0.0293959, 0.0465569 |
| `Seq` | 1T | `3286645` | 512 | `f64` | `0` | 5.585020 | 5.583908–5.592478 | 1.000 | 8.7321e-42, 0 |
| `Seq` | 1T | `3286645` | 512 | `c64` | `0` | 10.187660 | 10.176153–10.197136 | 1.000 | 0.00179725, 0.0651647 |
| `Seq` | 1T | `3286645` | 1024 | `f64` | `0` | 43.032282 | 43.026951–43.053745 | 1.000 | -2.99228e-79, 0 |
| `Seq` | 1T | `3286645` | 1024 | `c64` | `0` | 80.678964 | 80.613921–80.789051 | 1.000 | -0.000887948, -0.0036635 |
| `Team8` | 8T | `3286646` | 128 | `f64` | `0-7` | 0.079858 | 0.079783–0.079913 | 0.707 | 4.69469e-11, 0 |
| `Team8` | 8T | `3286646` | 128 | `c64` | `0-7` | 0.165574 | 0.165205–0.166139 | 0.739 | -0.10303, 0.1828 |
| `Team8` | 8T | `3286646` | 256 | `f64` | `0-7` | 0.507121 | 0.506871–0.509639 | 0.655 | 2.10457e-21, 0 |
| `Team8` | 8T | `3286646` | 256 | `c64` | `0-7` | 0.830651 | 0.829887–0.834988 | 0.577 | 0.0293959, 0.0465569 |
| `Team8` | 8T | `3286646` | 512 | `f64` | `0-7` | 2.853386 | 2.852679–2.854438 | 0.511 | 8.7321e-42, 0 |
| `Team8` | 8T | `3286646` | 512 | `c64` | `0-7` | 4.286397 | 4.275158–4.296456 | 0.421 | 0.00179725, 0.0651647 |
| `Team8` | 8T | `3286646` | 1024 | `f64` | `0-7` | 15.670871 | 15.659639–15.698305 | 0.364 | -2.99228e-79, 0 |
| `Team8` | 8T | `3286646` | 1024 | `c64` | `0-7` | 24.896684 | 24.753292–25.273295 | 0.309 | -0.000887948, -0.0036635 |
| `Team32` | 32T | `3286647` | 512 | `f64` | `0-31` | 2.211923 | 2.210792–2.213217 | 0.396 | 8.7321e-42, 0 |
| `Team32` | 32T | `3286647` | 1024 | `f64` | `0-31` | 8.584539 | 8.546954–8.637948 | 0.199 | -2.99228e-79, 0 |

## Files

- `README.md`: provenance, dry-run Slurm accounting (job `3285453`), production chain layout,
  and the production harvest (jobs `3286645`–`3286647`) including the frequency, boost, governor,
  cross-node and L3-locality caveats.
- `manifest.json`: dry-run manifest from ohtaka job `3285453`.
- `records.jsonl`: dry-run `--smoke` record from ohtaka job `3285453` (`timing: null`).
- `validation.json`: passing validation receipt (`ok: true`, `errors: []`) from job `3285453`.
- `production/`: production harvest copied from ohtaka run group `20261226T235049Z`: each job's
  `manifest.json`, `records.jsonl` and `validation.json`, plus `cross_checks.json` for Team8 and
  Team32.
- `ohtaka-team32.sbatch`: single-class Slurm worker script (`prepare | dry-run | real <Seq|Team8|Team32>`).
- `submit.sh`: submission helper (`[--no-submit] prepare | dry-run | real`) that emits the
  3-job `afterany` dependency chain.
- `rows.tsv`: 18 harvested real-run cell rows (one per cell) with identity, affinity, runtime
  lane, Pfaffian value and timing statistics; `mhz` is `unrecorded` on every row.
- `jobs.tsv`: the three production jobs with chain dependency, state, exit code, elapsed,
  node-hours, node accounting and `mhz`/`cpufreq_boost`/`governor` = `unrecorded`.

273503a6915e2e4e1c21dd1831b9cabb3df5716f

# p306.1: colmat-rs#80 Team32 ohtaka probe scripts and dry-run record

> **No timed benchmark numbers are measured or claimed in this PR.** Only the ohtaka dry-run
> smoke record (job `3285453`, `--smoke`, `timing: null`) and the production sbatch/submit scripts
> are committed here. The 3-job real run is submitted only after the owner's explicit yes.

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

## Files

- `README.md`: provenance, dry-run Slurm accounting (job `3285453`), and production chain layout.
- `manifest.json`: dry-run manifest from ohtaka job `3285453`.
- `records.jsonl`: dry-run `--smoke` record from ohtaka job `3285453` (`timing: null`).
- `validation.json`: passing validation receipt (`ok: true`, `errors: []`) from job `3285453`.
- `ohtaka-team32.sbatch`: single-class Slurm worker script (`prepare | dry-run | real <Seq|Team8|Team32>`).
- `submit.sh`: submission helper (`[--no-submit] prepare | dry-run | real`) that emits the
  3-job `afterany` dependency chain.

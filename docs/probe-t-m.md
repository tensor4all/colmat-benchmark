# Team (`T1`, `T1c`, `T2`, `T3`, `T4p`) and Machine-State (`M`) Probes

Covers [colmat-benchmark#269](https://github.com/tensor4all/colmat-benchmark/issues/269)
(`T1`, `T1c`, `T2`, `T3`, `T4p`) and
[colmat-benchmark#271](https://github.com/tensor4all/colmat-benchmark/issues/271) (`M`),
using the flat `colmat-probe/1` schema (`scripts/probe_record.py`) and declared
`colmat-probe-grid/1` YAMLs (`benchmarks/probes/*.yaml`).

## Grid and producer status

| Grid ID | Class | Issue | Producer status | Notes |
| --- | --- | --- | --- | --- |
| `T1-team-sync` | `T1` | #269 | Wired in PR #284 | `fbench/src/bin/probe_t1.rs`, `scripts/probe_t1.py` (not duplicated here) |
| `T1c-team-contention` | `T1c` | #269 | Wired in PR #284 | `fbench/src/bin/probe_t1c.rs`, `scripts/probe_t1c.py`; declares `idle_gate: skip` (not duplicated here) |
| `T2-team-decomposition` | `T2` | #269 | **`pending`** | `colmat::utils::team::{TILED_CEILING, tile_grid}` are `pub(crate)` in `colmat 0.35.0`/`0.36.0`; `matmul` exposes no public selector to force `tile_grid` vs `job_grid` vs `depth_split`. Grid YAML declares `small-team` (`32^3..256^3`) and `tiled-ceiling` (`384^3..544^3`, including `480^3` and `512^3`) in F and C order. |
| `T3-width-choice` | `T3` | #269 | Wired on `main` | `scripts/tune_sweep.py`, `benchmarks/tuning/gemm-f64.yaml`, `fbench/src/bin/tune_gemm.rs` |
| `T4p-placement-policy` | `T4p` | #269 | Wired in PR #284 | `fbench/src/bin/probe_t4p.rs`, `scripts/probe_t4p.py` (not duplicated here); requires a multi-socket host (e.g. `ohtaka`) for cross-NUMA `Close` vs `Spread` |
| `M-machine-state` | `M` | #271 | Wired in PR #284 | `fbench/src/bin/probe_m.rs`, `scripts/probe_m.py` (not duplicated here) |

## Running declared probes on `evo2` under Slurm

Use [`scripts/evo2/probe.sbatch`](../scripts/evo2/probe.sbatch) from a host with SSH access to
`evo2` (never from a login shell without Slurm, and never on a non-measuring worker host).
Strictly **one probe grid per Slurm job**:

```sh
# Short perf partition (max 30 min walltime, enforced fail-closed):
ssh evo2 "cd \$HOME/work/colmat-probes/checkout && sbatch --parsable --chdir=\$HOME/work/colmat-probes/checkout scripts/evo2/probe.sbatch T1-team-sync"

# Longer bench partition (e.g. full T3 forced-width sweep):
ssh evo2 "cd \$HOME/work/colmat-probes/checkout && sbatch --parsable --partition=bench -t 04:00:00 --chdir=\$HOME/work/colmat-probes/checkout scripts/evo2/probe.sbatch T3-width-choice"

# Contention probe T1c (declares idle_gate: skip by design):
ssh evo2 "cd \$HOME/work/colmat-probes/checkout && sbatch --parsable --chdir=\$HOME/work/colmat-probes/checkout scripts/evo2/probe.sbatch T1c-team-contention"
```

Fail-closed guarantees in `scripts/evo2/probe.sbatch`:
- Reuses `scripts/evo2/common.sh`, calling `evo2_check_power_state "$host_root" <phase>` (two
  arguments: `root`, `phase`) at `pre`, `pre-probe`, and `post`.
- Refuses missing `SLURM_JOB_ID`, `perf` walltime `> 30m`, `producer.status != wired`, multiple
  grids in one job, safety-bypass flags (`--allow-boost`, `--unpinned`, `--target-cpu=native`),
  and output paths under worker slot directories (`projects/workers/`).
- Writes outputs under `$HOME/work/colmat-probes-evo2/<grid-id>-job-<SLURM_JOB_ID>` (or
  `EVO2_PROBE_WORK_ROOT`) and captures per-CPU MHz snapshots (`evo2_cpu_freq_pre.json`,
  `evo2_cpu_freq_post.json`).
- Runs `scripts/probe_record.py validate` and `scripts/probe_grid.py check-records` after
  measurement.

## Analyzing saved `colmat-probe/1` records (`scripts/probe_analyze_tm.py`)

`scripts/probe_analyze_tm.py` validates every input via `probe_record.validate_probe_path`
before analyzing and applies `pair_feature_arms_v1` (`scripts/tune_analyze.py`):

```sh
# T1: team sync overhead (create, empty_dispatch, barrier) per width & L3 domain
python3 scripts/probe_analyze_tm.py t1-sync <t1-records.jsonl> [--base <baseline-t1.jsonl>]

# T3: width-choice regret ratio (cost-model width vs forced-width best)
python3 scripts/probe_analyze_tm.py t3-regret <t3-records-or-tune-dir> [--cost-model-json model.json]

# T2: automatic tile_grid vs job_grid crossover finder + 480^3/512^3 TILED_CEILING summary
python3 scripts/probe_analyze_tm.py t2-crossover <t2-records.jsonl>

# T1c: paired pre-/post-threadteam-rs#114 contention comparison
python3 scripts/probe_analyze_tm.py t1c-paired --base <pre-114.jsonl> --candidate <post-114.jsonl>

# T4p: Close vs Spread vs Auto width-aware placement boundary (multi-socket run)
python3 scripts/probe_analyze_tm.py t4p-policy <t4p-records.jsonl>

# M: member vector state (paired pre-/post-private-gemm-x86#31), first call, and per-process spread
python3 scripts/probe_analyze_tm.py m-state <post-fix.jsonl> --base <pre-fix.jsonl> \
  --process-run <proc2.jsonl> --process-run <proc3.jsonl>
```

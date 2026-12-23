# Probe harness: `colmat-probe/1` record schema and declared YAML grids

Implements [colmat-benchmark#267](https://github.com/tensor4all/colmat-benchmark/issues/267) on top
of the stage-1 tuning harness ([`docs/tuning-harness.md`](tuning-harness.md), #152) and the design
in `tensor4all/tensor4all-meta` `docs/design/colmat-benchmark-probes.md` §3–§4 and
`colmat-next-rs` `docs/design/kernel-selection.md` §6 and §8.2.

Every probe class shares **one flat record schema** (`colmat-probe/1`, a superset of
`colmat-tune/1`) and **one declared YAML grid schema** (`colmat-probe-grid/1`), reusing #152
(`scripts/tune_sweep.py`) and `campaign_toolkit` (`descriptor`, `hostinfo`, `frequency`,
`benchmarks/scripts/pinned.sh`).

## Files

| Path | Role |
|---|---|
| `scripts/probe_record.py` | `colmat-probe/1` schema, per-class validator, and read-only legacy readers for `colmat-tune/1` (#152) and `driver-bench/1` (#224) |
| `scripts/probe_grid.py` | `colmat-probe-grid/1` parser/validator, execution planner (reusing `tune_sweep` and `campaign_toolkit`), and `check_record_against_grid` verifier |
| `benchmarks/probes/**/*.yaml` | Declared YAML grids covering all 21 probe classes (`M`, `K1`–`K3`, `S1`–`S2`, `B1`–`B2`, `F1`–`F3`, `T1`, `T1c`, `T2`, `T3`, `T4`, `T4p`, `D`, `O`, `C`, `V`) |
| `tests/test_probe_harness.py` | Fixed-input tests for schema validation, legacy readers, counting-probe CI discipline, and grid membership enforcement |
| `tests/test_probe_producers.py` | Hermetic fake-checkout tests for the wired producers: `--dry-run` plans, counting-producer record assembly/validation, and pin/checkout-missing refusals |

## Record schema: `colmat-probe/1`

One flat JSON object per record (no per-class schema forks; class-specific requirements live in
`probe_record.CLASS_RULES`):

- **Identity & experiment:** `schema` (`"colmat-probe/1"`), `class` (one of the 21 classes),
  `probe`, `knob`, `knob_value`, `held_fixed` (mapping of pinned knobs).
- **Target & problem:** exactly one of `primitive` or `driver` (mutually exclusive), `dtype`, `m`,
  `n`, `k` (`null` allowed for 2D drivers/leaves), `strides` (`{operand: [row_stride, col_stride]}`),
  optional `row_stride` / `col_stride`, `layout_class` (cross-checked against `strides`,
  `row_stride`/`col_stride`, and `flags`), `width_requested`, `width_effective`
  (`<= width_requested`).
- **Environment & provenance:** `placement` (`{mode, cpus, l3_domain, node, ...}`), `host_class`
  (mandatory canonical lowercase slug on every record; never absent, `"unknown"`, or `"native"`),
  `isa`, `kernel` (required for `K1`–`K3`, `S1`, `S2`), `revisions` (`harness` plus `colmat` or
  paired `base` and `candidate`, all 40-character lowercase hex SHAs; short SHAs, `"unknown"`,
  uppercase hex, `*_dirty: true` on native records, and missing keys are refused), `toolchain`
  (`-C target-cpu=native` in `rustc`, `target_cpu`, `rustflags`, etc. is refused),
  `binary_sha256` (required 64-char hex on native records; `null` is only permitted on legacy
  imports unless `--strict-sha` is set). For K1, `revisions.colmat` is campaign context from
  `pins/colmat.rev`, not the measured kernel's provenance: use `kernel_crate` for the
  `t4a-private-gemm-x86` version and checksum.
- **Measurement gate evidence (fail closed on timing records):**
  - `slurm_job_id` (or `slurm.job_id`): required positive Slurm job id (e.g. `"4242"` or `"4242_1"`)
    naming the `sbatch` allocation that produced the measurement.
  - `freq_active_peak_min_khz` (present and `>= 2850000`) and `freq_active_core_ok` (`true`):
    required active-core frequency evidence (top-level or under `frequency`); missing, below floor,
    or `false` is an error.
  - Row/run status: `status` / `row_status` of `failed` or `superseded` (or any non-passing status),
    or a non-empty `failed_cells` list on either a record or its run manifest (`manifest.json` /
    `run.yaml`), is an error.
- **Timing (`timing`):** `{median_ns, iqr_ns, min_ns, rep_medians_ns, sample_count, order}` (plus
  optional `q25_ns`, `q75_ns`, and required `stages_ns` for class `O`). Required for timing
  classes; **must be `null`** for counting classes (`S1`, `F1`, `C`).
- **Counters (`counters`):** `{calls, plan_builds, scratch_queries, validations, dispatches,
  allocations, scratch_bytes, scratch_high_water_bytes}` (plus optional `routes` map on `S1`).
  Required with class-specific keys for `S1`, `F1`, `C`, and `F3`.

All `colmat-tune/1` fields (`shape_group`, `row_stride`, `col_stride`, `flags`, `candidate`,
`scratch_bytes`, `residual`, and single-sample `rep`/`sample`/`ns`) remain valid on
`colmat-probe/1`.

## Producer wiring status (`producer:` marker)

Every declared YAML grid under `benchmarks/probes/` declares a `producer:` mapping:

The repository declares **23 grids** under `benchmarks/probes/` (the 21 probe classes plus the
two extra B2 stride grids under `b2-stride/`): **20 wired**, **3 pending**. Issue #281 opened with
19 producer-pending grids when only `T3` and `V` were wired; 15 of those have since been wired
(including `F1`, `F2`, `S1`, `S2` and `B1` in #323 and `K2`/`F3` in this change), then `K3` in #340, leaving 3
pending grids.

- **`producer.status: wired`** with `entrypoint:` (and optional `grid:`): the repository can produce
  records for this grid end-to-end today. Currently **20 grids** are wired:
  - `T3-width-choice.yaml` (`probe: gemm-f64`, entrypoint `scripts/tune_sweep.py`,
    `benchmarks/tuning/gemm-f64.yaml`)
  - `V-driver-validation.yaml` (`probe: driver-bench`, entrypoint `driver-bench/run.sh`)
  - `C-contract.yaml` (`probe: backend-contract`, entrypoint `scripts/probe_c.py`, binary `probe_c`, counting/CI-safe)
  - `M-machine-state.yaml` (`probe: machine-state`, entrypoint `scripts/probe_m.py`, binary `probe_m`)
  - `B2-stride-sensitivity.yaml` (`probe: trsm-gemm-stride-aliasing`, entrypoint `scripts/probe_b2.py`, binary `probe_b2`)
  - `b2-stride/B2-stride-270.yaml` (`probe: stride-sensitivity-270`, entrypoint `scripts/probe_b2_stride.py`, binary `probe_b2_stride`)
  - `b2-stride/B2-trsm-upanel-234.yaml` (`probe: trsm-upanel-stride-aliasing-234`, entrypoint `scripts/probe_b2_stride.py`, binary `probe_b2_stride`)
  - `T1-team-sync.yaml` (`probe: team-sync-overhead`, entrypoint `scripts/probe_t1.py`, binary `probe_t1`)
  - `T1c-team-contention.yaml` (`probe: team-sync-contention`, entrypoint `scripts/probe_t1c.py`, binary `probe_t1c`)
  - `T4p-placement-policy.yaml` (`probe: team-placement-policy`, entrypoint `scripts/probe_t4p.py`, binary `probe_t4p`)
  - `D-driver-constants.yaml` (`probe: driver-block-sweep`, entrypoint `scripts/probe_d.py`, binary `probe_d`)
  - `K1-register-tile.yaml` (`probe: microkernel-register-tile`, entrypoint `scripts/probe_k1.py`, binary `probe_k1`; declares `producer.requires: [slurm_job_id]`)
  - `F1-call-counts.yaml` (`probe: driver-call-counts`, entrypoint `scripts/probe_f1.py`, binary `probe_f1` in `next-probes/`, counting/CI-safe)
  - `F2-fixed-cost.yaml` (`probe: primitive-fixed-cost`, entrypoint `scripts/probe_f2.py`, binary `probe_f2` in `next-probes/`)
  - `S2-kernel-ab.yaml` (`probe: gemm-force-kernel`, entrypoint `scripts/probe_s2.py`, binary `probe_s2` in `next-probes/`)
  - `S1-kernel-route.yaml` (`probe: gemm-kernel-route`, entrypoint `scripts/probe_s1.py`, binary `probe_s1` in `next-probes/`, counting/CI-safe)
  - `B1-cache-blocking.yaml` (`probe: gemm-pack-rhs`, entrypoint `scripts/probe_b1.py`, binary `probe_b1` in `b1-probe/`)
  - `K2-leaf-kernels.yaml` (`probe: leaf-kernels`, entrypoint `scripts/probe_k2.py`, binary `probe_k2` in `next-probes/`, `tuning` feature)
  - `F3-scratch-bounds.yaml` (`probe: scratch-bounds`, entrypoint `scripts/probe_f3.py`, binary `probe_f3` in `next-probes/`)
  - `K3-copy-packing.yaml` (`probe: copy-packing`, entrypoint `scripts/probe_k3.py`, binary `probe_k3` in `next-probes/`)
- **`producer.status: pending`** with `tracking_issue:` and `needed:`: the remaining **3 grids**
  (`T2-team-decomposition`, `T4-placement`, `O-overlap-stages`) remain pending
  because the upstream kernel/driver hooks in `t4a-private-gemm-x86`, `colmat-rs`, or
  `colmat-next-rs` are missing. `T4-placement` tracks `tensor4all/colmat-next-rs#79` (the 0.1.33 pin
  already contains merged t4a-private-gemm-x86#40, i.e. `PackDomain` and shape-dependent
  `gemm_stack_bytes`; only the multi-node criterion of `tensor4all/t4a-private-gemm-x86#37` stays
  open); `T2` and `O` keep the follow-up #290 (split from #281) and umbrella #273.
  `scripts/probe_grid.py` (`check_record_against_grid`) **fails closed** and refuses any record for
  a grid whose `producer.status != "wired"`.

## Running a wired producer (`scripts/probe_runner.py`)

- **Output.** `--out DIR` is required (or `PROBE_RESULTS_BASE`, then the run goes to
  `$PROBE_RESULTS_BASE/<grid-id>/<UTC stamp>`); a directory inside the harness checkout is refused.
- **One attempt, one file.** Each `(width, rep)` execution (each `(width, rep, policy)` for `T4p`)
  writes its own `attempts/attempt-<stem>.jsonl`; the binaries truncate `--out` on every execution
  and `pinned.sh` gets `PINNED_CSV` set to that file, so a rejected attempt is archived as
  `attempt-<stem>.jsonl.rejected.*/result.csv` before the retry and never merged. The runner refuses
  an attempt file with a duplicated `(cell, candidate)` or a row from another rep.
- **Failed cells.** A missing row, a failed correctness check, a row without samples or an execution
  that exits non-zero is a failed cell: the manifest lists it in `failed_cells` with `cell_id`,
  `candidate`, `rep`, `reason` and the `action` taken. `correctness.on_failure: fail_run` promotes
  nothing (`status: failed`, non-zero exit); `drop_candidate_from_cell` / `report` drop every rep of
  the failed `(cell, candidate)` and promote the rest (`status: partial`, exit 1).
- **Frequency.** Sampling uses `campaign_toolkit.frequency.Sampler` pinned to the row's observer
  CPUs; with the idle gate it runs under `frequency.run_pinned` (boundary protocol b1), so only the
  accepted window counts for `freq_active_peak_min_khz`. The manifest's `attempts[]` keeps the
  pre-check and post-check samples, the busy-before retries, the rejected attempts (with archives)
  and the accepted window's sample count apart.
- **T4p masks.** `close` packs the width into the fewest L3 domains, `spread` takes CPUs round-robin
  across L3 domains, and `auto` runs on the profile's default row; each policy is launched on its own
  mask (from `--sysfs-root`'s L3 topology) and the masks, observers and whether close and spread
  differ are recorded under `placement_policy_cpu_sets` in the manifest. A host with one L3 domain
  is refused. The process's reported `Cpus_allowed_list` must equal the mask on every rep.
- **Expected set = the grid.** A candidate may declare `targets: [...]` (only those primitives/drivers)
  and `min_width: N`; `expand_probe_cells` applies them, and each cell expects back exactly its own
  candidates. `M-machine-state` uses this to declare the pairs `probe_m` measures: `after-leader-gemm`
  and `after-member-gemm` only on `scalar_after_gemm` (the latter from 2T on, a 1T team has no
  member), `first-call` only on `first_call_gemm`. The cell key includes `order`.
- `probe_d` sweeps one constant per driver: `LltParams::block_size` for `llt`, and for `lu`
  `recursion_threshold` (colmat's partial-pivoting LU does not read its `block_size` field).
- `--binary` needs `--colmat-rev` (or `--colmat-checkout`); it is refused outright for the
  standalone-workspace producers (`probe_f1`, `probe_f2`, `probe_s1`, `probe_s2`, `probe_b1`,
  `probe_k2`, `probe_f3`, `probe_k3`),
  whose revision identity comes from `pins/colmat.rev` and the workspace `Cargo.lock` rather than
  from the supplied executable. `--colmat-rev` and `--colmat-checkout` are likewise refused for
  those producers, with or without `--binary`. `--allow-dirty` waives only the dirty-revision
  refusal of the validator, not the rest of it.
- **Slurm-free paths.** `--dry-run` on any producer validates the declared grid and prints the
  expanded plan (`probe_grid.plan_probe_run` / `expand_probe_cells`) without building, measuring,
  or requiring Slurm; `python3 scripts/probe_grid.py validate` validates all declared grids.
  `--dry-run` does not assemble or validate records. The **counting producers**
  (`S1-kernel-route` via `scripts/probe_s1.py`, `F1-call-counts` via `scripts/probe_f1.py`, and
  `C-contract` via `scripts/probe_c.py`) are the only Slurm-free full-run route: they skip the
  Slurm job-id requirement, idle gate and frequency floor, so grid expansion, binary execution,
  record assembly and validation all run on any host and in CI. Every timing producer requires a
  valid `SLURM_JOB_ID` for a full run; its record assembly and validation are exercised without
  Slurm only by the fixed-input unit tests in `tests/test_probe_producers.py`.

## K2 and F3 producers (`scripts/probe_k2.py`, `scripts/probe_f3.py`)

`probe_k2` runs one call of each leaf primitive (`potrf_leaf`, `lu_leaf`, `swap_rows`, and the
small-order triangular solve labelled `trsm_small` because colmat-next-rs exposes no separate
small-trsm leaf entry) at the declared leaf sizes on one thread. Its two declared arms are the
native default leaf selection and a candidate forcing the scalar leaves and the in-place trsm
strategy through `COLMAT_FORCE_KERNEL` (`tuning` feature). The plan and its scratch are built
once per cell, and the recorded `kernel` is the leaf kernel the plan selected.

`probe_f3` times the scratch-bound query (`matmul_scratch`, `trsm_scratch`,
`llt_in_place_scratch`, `lu_in_place_scratch`) for the declared primitives and drivers at widths
1 and 8, reports `scratch_bytes` (`ScratchReq::caller_backed`) against the
`scratch_high_water_bytes` measured by the dual-sentinel `MemStack` scan, and checks the
numerical result once outside the timed query.

## K3 producer (`scripts/probe_k3.py`)

`probe_k3` times the copy kernels of colmat-next-rs on one thread through their public entries:
`copy_across_layouts` (`layout_copy`), `MatMut::copy_from_triangular_lower` (`tri_copy`, recorded
`kernel` `tiled` or `elementwise` as `tile_copy_pays` decides) and the `copy_from` round trip
`trsm` runs through its staged buffer (`stage_rhs`). A sample is the time of one measured
operation — one copy for `layout_copy` and `tri_copy`, and for `stage_rhs` the whole round trip
(copy out into the staged buffer plus copy back) — averaged over enough iterations to cover 65536
elements (`m * n`), on warm buffers. At the measured revision no driver calls `copy_across_layouts`
or `copy_from_triangular_lower`; they are the library's copy kernels, not a term of the LU or LLT
drivers.

The staged buffer's column stride restates `trsm`'s private `stage::staged_stride` (a layout
parameter; a public hook would remove the restatement). A shape of a `shapes` group may declare
`targets` (the shape is reserved for them, and they run only on reserved shapes) and `ld` (the
column stride of a column-major source, replacing the `orders` axis).

`pack_b` is not measured: `pack_rhs` of `t4a-private-gemm-x86` is private and runs only inside
`gemm_*`. The grid lists it under `unreached`.

## K1 producer (`scripts/probe_k1.py`)

K1 is wired with `producer.requires: [slurm_job_id]` because timing requires a valid
`SLURM_JOB_ID`; the grid's default profile (`evo2-zen5-16c-smt-off`) is non-Slurm, so a timed run
needs a Slurm profile/job allocation.

`scripts/probe_k1.py` expands `benchmarks/probes/K1-register-tile.yaml`, runs `fbench`'s
`probe_k1` binary (built with `--locked` and the default compiler target, no `-C target-cpu`),
and writes `records.jsonl` plus `manifest.json`. The binary picks AVX-512F or AVX2+FMA kernels
of `t4a-private-gemm-x86` at run time and times one microkernel call on pre-packed A and B at
`l1`, `l2`, `cstream` and `ccold` (the residencies of `colmat-rs#278`) for `f64`, `f32` and
`c64`; these values supersede §3 of the design for K1 residency only. Besides the standard timing block each record carries `flop_per_cycle` (median/Q1/Q3
from the cycle counter samples), `cycles_source`, `kc`, `mr`, `ldc` and the kernel table/crate
identity. Sets must use the same cycle source to be pooled; `cycle_measurements_by_set`
records each set's source and before/after calibration in GHz (null for PMU samples).
Active-core frequency is sampled during the measurement from the profile's observer CPUs, records
are written under `attempts/` and promoted only after `pinned.sh` accepts the run, and the
`target/campaign.lock` is held across the build and timing.
`python3 scripts/probe_k1.py --dry-run` prints the plan without building or measuring.

## Counting probes (`S1`, `F1`, `C`)

Counting probes carry deterministic counters and **no timing** (`timing: null`), declare
`idle_gate: skip` with no `repetitions` or `noise_rule`, and require no hardware profile, Slurm
job id, frequency floor, or `pinned.sh` so they can run on any host and in CI.

## Reading legacy records without rewriting old data

Legacy `#152` (`colmat-tune/1`) and `#224` (`driver-bench/1`) files are detected from the on-disk
schema (a native `colmat-probe/1` file cannot bypass fail-closed checks by setting `source_schema`):

- `#152` (`colmat-tune/1` JSONL or run directory): read as class `T3` (forced-width `team-*`
  candidates, `probe: gemm-f64`) or `B1` (override with `--class B1`), computing `timing` from the
  raw samples and preserving all original fields.
- `#224` (`driver-bench/1` raw `samples.jsonl` or `manifest.json` + `summary.md` directory):
  read as class `V`. `driver-bench/run.sh` writes `provenance: {width_requested, width_effective,
  layout_class, reps, order}` into `manifest.json` for new runs; the readers take width, layout,
  and order from the manifest or sample records and refuse (rather than invent) any missing field,
  including earlier provenance-free summaries under `driver-bench/results/`.

```bash
# Validate legacy #152 records as colmat-probe/1
python3 scripts/probe_record.py validate \
  tests/fixtures/tuning_gemm_f64_fixture.jsonl

# Validate all declared YAML probe grids (and class coverage)
python3 scripts/probe_grid.py validate

# Check that records belong strictly to a declared grid (nothing timed that is not declared)
python3 scripts/probe_grid.py check-records \
  --grid benchmarks/probes/T3-width-choice.yaml \
  tests/fixtures/tuning_gemm_f64_fixture.jsonl
# For a #224 driver-bench run whose manifest.json records `provenance`:
python3 scripts/probe_grid.py check-records \
  --grid benchmarks/probes/V-driver-validation.yaml \
  <driver-bench-run-dir>
```

## Collaborator collect bundles (`colmat-probe collect`, #274)

`colmat-probe collect` produces `colmat-probe/1` records plus a self-contained bundle
(`bundle.json`, `records.jsonl`, `grids/<id>.yaml`), described in
[`docs/collect.md`](collect.md). Its records carry a `collect` mapping
(`collector: colmat-probe`, a 40-char collector revision, the set name and the idle evidence)
instead of a Slurm job id: a collaborator host has no sbatch allocation, and the run is
unprivileged. `probe_record.validate_probe_record` therefore accepts the collect provenance in
place of `slurm_job_id` only when the importer declares collect mode, rejects mixed
collect/Slurm provenance, and accepts a recorded below-floor frequency (keeping
`freq_active_core_ok` truthful) only for those collect-mode records; the frequency floor still
fails closed for Slurm/native records. `scripts/probe_import.py` validates the bundle digest, privacy, every
record and its bundle grid, and provides offline replay, import, holdout and candidate-table
subcommands.

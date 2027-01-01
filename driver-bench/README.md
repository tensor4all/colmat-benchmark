# driver-bench: LLT and LU drivers, colmat-next against colmat-rs

A standalone Rust benchmark of two factorization drivers on one thread: the Cholesky factorization
(`llt`) and the LU factorization with partial pivoting (`lu`) of colmat-next-rs (`colmat-lapack` on
`NativeBackend`), against the same factorizations in colmat-rs. It is the benchmark behind
tensor4all/colmat-next-rs#83's serial check, added here so that its numbers can be reproduced.

It is separate from the publication suites and from the tuning-harness runner of #152. A
factorization's input has to be built and restored outside the timed region, and it needs its own
residual check, so it is not a cell of #152's grid. Its records reuse #152's raw-data fields, so a
later stage of that runner can ingest these samples without a second schema (maintainer's direction
on tensor4all/colmat-next-rs#83).

## Layout

| Path | What |
|---|---|
| `colmat-next/` | the colmat-next-rs side: one crate, its own workspace and `Cargo.lock`. The measured revision is the `rev` of its `colmat-*` dependencies. |
| `colmat-rs/` | the colmat-rs side, the same way (`colmat` at its `rev`). |
| `common.rs` | shared by both (`include!`): the inputs, the residual checks, priming, the timing loop and the JSONL record. |
| `build.rs` | shared by both: puts the candidate name, the library revision (from `Cargo.lock`) and `rustc -V` into the binary. |
| `run.sh` | builds both with `--locked`, then times every cell with the two candidates interleaved. |
| `summarize.py` | turns a run directory into a Markdown table. It reads only the saved data. |

Each side is a crate of its own because the two libraries do not build in one dependency graph:
colmat-next-rs patches `t4a-gemm` to a git revision (repeated in `colmat-next/Cargo.toml`, since a
workspace's `[patch]` does not reach a dependent), and colmat-rs builds with the dependencies it ships
with. Neither crate is a member of this repository's `fbench` workspace.

## What is timed

For each primitive (`llt`, `lu`), dtype (`f64`, `c64`) and order `n` (16 to 4096 by default), on
`Par::Seq`:

1. **Input.** An `n x n` column-major matrix is built from a hash of `(i, j)`, the same on both sides:
   - LU: entries in [-1, 1];
   - LLT: Hermitian with diagonal `n + 1`.
2. **Residual check.** One factorization is checked before anything is timed. The check is
   `‖P·A·x − L·(U·x)‖∞` (or `‖A·x − L·(Lᴴ·x)‖∞`) over `n · ‖A‖∞ · ‖x‖∞ · ε`, with a fixed vector
   `x`, and a cell above 100 stops the run. This is an O(n²) check, so it catches a wrong factor or
   permutation; it does not compare rounding.
3. **Priming.** A spin for `BENCH_PRIME_MS` (default 1000) of wall time before every cell, whatever
   its size.
4. **Timing.** Samples of one factorization each. The input is copied back outside the timed
   region, and the scratch is allocated once per cell, so it is not timed. Sampling continues until
   `BENCH_MS` (default 400) of timed calls and at least `BENCH_MIN_SAMPLES` (11, so that a 4096 LU stays within minutes), and stops at
   `BENCH_MAX_SAMPLES` (1001).

`run.sh` runs every `(primitive, dtype)` as an ABBA pair by default: colmat-next, colmat-rs,
colmat-rs, colmat-next (`BENCH_REPS`, default 2). It removes the ambient thread variables from the
measured process.

## Running

```bash
driver-bench/run.sh                       # all cells, into driver-bench/target/runs/<UTC time>/
BENCH_SIZES=16,32,64 BENCH_PRIMITIVES=lu BENCH_DTYPES=f64 driver-bench/run.sh /path/to/out
python3 driver-bench/summarize.py /path/to/out    # again, from the saved data
```

## Probe prediction and residual (#272, class V)

```bash
BENCH_PREDICT=1 driver-bench/run.sh /path/to/out   # f64, n = 16..256, 3 sets
python3 driver-bench/predict.py /path/to/out       # the prediction tables again, from saved data
```

Each set times the two drivers and then every input of the prediction, at the colmat-next revision
of `colmat-next/Cargo.toml` (`next-probes/` must be pinned to the same one):

| Input | Source |
|---|---|
| calls and shapes | `next-probes` `probe_v_calls` (`trace-plans`): one `llt_in_place` / `lu_in_place` per order |
| kernel time | `probe_v_time` (no features): the run of a built plan at each distinct top-level shape and the driver's strides |
| F2 plan and stack check (a `gemm` check standing in) | colmat-next-rs `examples/f2_per_call.rs`, cloned into `target/` at that revision |
| driver plan | `probe_v_time`: `LltPlan::new` / `LuPlan::new` |
| kernel time in place (second rule) | `probe_v_time`, `in_place`: the same calls with their operands in one matrix, as in the driver, and `swap_rows` on the driver's pivots |
| the driver's own time (second rule) | `probe_v_split --own`: the driver less the replay of its calls, plus the replay's overhead, per order |

`run.sh` prints the prediction and residual itself: its last step, `summarize.py`, appends the
`predict.py` tables to `summary.md` when the run directory has `components/`.

`predicted = Σ kernel + Σ (F2 plan) + one stack check + driver plan`, `residual = measured −
predicted`. The displayed residual is the median of paired per-set differences, not the difference
of the displayed medians. A cell is flagged when two `[min, max]` ranges do not overlap: that of the measured
per-set medians (one value per set, not the individual repeats) and that of the per-set predictions.
This is the noise rule of `benchmarks/probes/V-driver-validation.yaml` (`set_statistic: median`).
With 3 sets each range spans 3 values, so a flag is weaker evidence than separated repeats: the
repeats of a flagged cell may still overlap the prediction. The fixed column is not monotone in `n`, in part because the driver plan is timed once per set.

### provisional rule: outermost calls only, F2 `plan` per call, one `gemm` check per factorization, pending #272

This is an assumption, not the settled Σ rule of #272. It is one switch, `RULE` in `predict.py`, and
every prediction table names it. It assumes:

- only the calls the driver makes itself are summed; the calls a `trsm` / `gemmt` makes are inside
  its run time;
- the per-call fixed cost is the F2 `plan` part; the order-1 `run` is left out, because the kernel
  time holds it;
- the driver checks its stack once per factorization. No F2 part measures that check: the `check`
  part of `gemm` at order 1 (`f2[("gemm", 1, "check")]`) stands in for it.

What the terms do and do not mean:

- A `trsm` or `gemmt` runs products of its own. `probe_v_calls` traces each alone on the same
  shape, requires the driver's trace to repeat it, and leaves those nested calls out of the sum.
- The run time includes the plan check and the dispatch; the plan build is not in it, so the F2
  `plan` part adds it once. F2's `run` at order 1 is not used.
- The F2 plan time is taken at the largest of orders 1, 4, 8, 32 that no dimension of the call is
  below, on a square shape.
- Kernels are timed alone and repeatedly, on hashed operands and, for `swap_rows`, hashed pivot
  offsets: the cache state and the pivots are not the driver's. That error stays in the residual,
  together with the driver's own work between calls. A negative residual means the provisional
  model overpredicts; neither sign isolates driver overhead or explains the colmat-next / colmat-rs gap.
- The right-hand sides of `trsm`, the block of `potrf_leaf` and the panel of `lu_leaf` are restored
  before each repetition, and the time of the restore alone is subtracted. The destinations of
  `gemm`, `gemmt` and `swap_rows` are not restored. A loop of the restore alone is twice as long in
  some processes on an M1 Pro; the second rule times it in another way.

### The second rule: the driver's own time, and the calls as the driver makes them

A run whose `components/` hold `set*.own.jsonl` gets a second set of tables, with the residual of both
rules side by side. The first rule is computed as before, also for the runs published without
these records. `OWN_RULE` in `predict.py` is the switch.

`predicted = Σ kernel in place + calls x own time per call`

- **The own time replaces the fixed cost.** Both hold the plans, so the sum would count them twice.
- **It is measured, not fitted to the residual.** `probe_v_split --own` times the driver and the
  replay of its recorded calls. The own time is `whole - replay + overhead`, as in the table of the
  next section: the replay costs something by itself, which the driver does not. Per driver, the time
  per call is the sum over n = 16, 24, 32 and 48 divided by the calls there. The other orders check
  it: the last table has the measured own time of each order beside the term. At the four orders
  themselves the term is not independent of the driver's time.
  **On the M1 Pro one constant per call does not hold at the larger orders:** the term is up to 2.3
  times the measured own time for LLT (n = 192) and 1.5 times for LU (n = 96), which makes the
  residual look smaller.
- **The kernels in place** have their operands where the driver has them, in one matrix, and
  `swap_rows` has the driver's pivots, averaged over its calls of the same shape. The values of all
  other operands stay hashed. The backend is called directly, without the replay's dispatch
  (`direct` below), so that the overhead of the replay is in neither term.
- **Every operand a kernel in place writes is put back** before each repetition, also those of
  `gemm`, `gemmt` and `swap_rows`, which the first rule leaves. The copy passes through the caches,
  so this raises some kernel times (`real - kept` below).
- **What stays in the residual:** what a call costs more in the driver's sequence than alone, the
  values of the operands, the clock around the driver, and the error of one constant per call.

### Where a residual goes (`probe_v_split`)

`next-probes` `probe_v_split` splits what a driver takes beyond its kernels, for LLT and LU. Only its
`--own` mode is an input of the prediction:

```bash
set -e   # a failed build must not run an old binary
cargo build --release --locked --manifest-path next-probes/Cargo.toml --bin probe_v_split
probe=next-probes/target/release/probe_v_split
"$probe" --check                     # nothing timed: the replay against the driver, bit by bit
for r in 1 2 3; do                   # three processes, one after the other
  # each with another length of the environment, which moves the stack
  env -u RAYON_NUM_THREADS -u OMP_NUM_THREADS -u OPENBLAS_NUM_THREADS -u MKL_NUM_THREADS \
    PADDING="$(printf 'x%.0s' $(seq $((r * 37))))" "$probe" > "split$r.jsonl"
done
```

Without options it runs both drivers at n = 16 to 256. `--driver lu --orders 120,128,136 --pad 0,8`
selects them; `--pad` adds elements to the column stride, to tell a cost of the call from one of a
power-of-two stride. Everything runs on one thread, one measurement after the other, on an idle
machine. The probe neither pins its thread nor controls or records the CPU frequency.

It records the driver's calls on a forwarding backend and replays them, in the driver's order and
on its matrix, without the driver. The JSON lines give nanoseconds, per call, per primitive and per
cell (driver, order, column stride):

| field | what is timed |
|---|---|
| `whole`, `replay` | the driver; its recorded calls without it. Both hold one reading of the clock, `clock` |
| `real` | the sum of the calls timed alone, on the operands and pivots they have in the driver |
| `kept` | as `real`, but the destinations of `gemm`, `gemmt` and `swap_rows` are not put back between repetitions |
| `direct` | as `real`, without the dispatch of the replay |
| `hashed` | as `real`, on hashed values and pivots at the same places |
| `apart` | as `hashed`, each operand in a copy of the matrix of its own |
| `probe` | as `probe_v_time` times them for the first rule |
| `overhead` | what the replay costs by itself: the median of `real - direct` over the calls, times their number |

The terms are computed **within one process**; the median, minimum and maximum over the three
processes are taken afterwards. `*_lo` and `*_hi` are the 10 and 90 % points of the blocks inside
one process, not that range.

| term | formula |
|---|---|
| driver's own time | `whole - replay + overhead` |
| sequence: what calls cost more in the driver's order than alone | `replay - clock - real` |
| operands: the error of hashed values and pivots | `real - hashed` |
| the three together | `whole - clock - hashed + overhead` |
| place: the error of operands in separate buffers | `apart - hashed` |

Except in `kept` and `probe`, every operand a call writes is put back before each repetition, and
the time of that copy is subtracted: what a second copy adds to the same loop. (Up to #364 it was
the time of a loop of copies alone, which is twice as long in some processes on an M1 Pro.) The copy also passes through the caches, which the
subtraction does not see, so `sequence` depends on this choice: `real - kept` says by how much.

The time of a call depends on the position of the stack. `probe_v_split` and `probe_v_time` run
every loop at another stack depth and take the median. For `probe_v_time` this changes an input of
the prediction: runs made before #364 have kernel times at one position per process. **`driver-bench` itself does not yet:** each
of its processes measures at one position, so its small spread does not show this effect.

A run directory holds:

- `manifest.json`: the host (model, OS, architecture, CPU count; no hostname), the harness commit
  and dirty state (`results/` aside), the binaries (relative to the repository), the `BENCH_*`
  settings and the placement;
- `samples.jsonl`: one record per sample;
- `summary.md`: per cell, the median, the IQR, the minimum, the median of each rep, and the
  colmat-next / colmat-rs ratio of the medians.

**Published runs.** A published run keeps its `summary.md` and its original `manifest.json` under `driver-bench/results/<host>/<UTC time>-<colmat-next rev8>/`. `<host>` is a short
machine label, not a profile of `benchmarks/profiles.yaml`. These runs sit outside the suites:
`data/results/`, `result/`, `validate_run` and `gen_index` do not see them. `samples.jsonl` of a
full run (about 64 MB for all cells) is not committed, so its table cannot be recomputed from the
tree; to check one, rerun at the revisions its summary names.

A published `BENCH_PREDICT=1` run also keeps `samples.jsonl.gz` (`gzip -9 -n samples.jsonl`) and
`components/`, so that `predict.py` and `summarize.py` can regenerate the tables without changing
any measurements, and a `NOTE.md` that
starts with the full harness commit, the host, the governor and the load. A reference-only run has a
`manifest.reference.json` beside the untouched `manifest.json`. `results/m5max-reference/` is such a
run. `results/m1pro/20261223T040033Z-00e48c95/` is the M1 Pro run of #272, on an idle host, and
`results/m1pro/20261229T030948Z-00e48c95/` the one with the records of the second rule, and
`results/evo2/20261231T061254Z-00e48c95/` the x86 run of #272 on EVO-X2 under Slurm (job 10350),
also with the records of the second rule.

`results/i9-13900hx-reference/` is **not** such a run. It has no samples and no F2 or kernel records,
so its numbers are outside the recomputable record: they are not measured cells of this benchmark,
have no publishable status, and serve only as an indication. The i9-13900hx rows are reference-only; the x86 run of #272 is `results/evo2/20261231T061254Z-00e48c95/` above.

**Placement.** On Linux, `BENCH_CPU=<list>` runs the measured process under `taskset -c`. Choose the
CPU set and the idle check as the shared measurement rules say (`tensor4all-agent-rules`,
`rules/benchmark/measurement.md`): the observer off the measured cores, and one measurement at a
time. macOS has no affinity control, so a run there is recorded as `unpinned`. On an Apple host the
timer ticks in 41.7 ns steps, which is coarse against the sub-microsecond `llt` at `n = 16`.

**Moving a revision.** Edit the `rev` in the side's `Cargo.toml`, then run
`cargo update -p colmat-core --precise <sha>` (or `-p colmat`) in that directory, and commit both
files. Every record carries the revision it was built at.

## Record (`samples.jsonl`, schema `driver-bench/1`)

| Field | Value |
|---|---|
| `primitive` | `llt` or `lu` |
| `dtype` | `f64` or `c64` |
| `m`, `n`, `k` | `n`, `n`, `null` |
| `row_stride`, `col_stride` | the input's strides, in elements |
| `flags` | `{"layout": "col-major"}` |
| `candidate` | `colmat-next` or `colmat-rs` |
| `width_requested`, `width_effective` | the cell's thread/team width: 1 and 1 for the single-thread LLT/LU drivers (`Par::Seq`), `threads` and `threads` for the GEVD driver |
| `isa` | the target architecture and the features the host offers, for example `aarch64+neon` or `x86_64+avx512f+avx2+fma` |
| `toolchain` | `rustc -V` of the build |
| `revisions` | `{candidate: commit}`, from `Cargo.lock` |
| `scratch_bytes` | the stack the call was given: the library's scratch query for this call |
| `residual` | the residual of step 2, in units of `n · ‖A‖ · ‖x‖ · ε` |
| `rep` | the rep of `run.sh` (`BENCH_REP`) |
| `sample`, `ns` | the sample's index in its cell and its time in nanoseconds |

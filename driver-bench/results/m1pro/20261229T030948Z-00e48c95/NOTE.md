harness `c3953c23777a67998f566e6a86e56de8480a9863` (`dirty: false`); host Apple M1 Pro (`arm64`, 8 CPUs), macOS 27.3.1; governor none (macOS exposes none); load average `1.09 1.51 2.36` at start, `1.07 1.13 1.65` at end; unpinned (macOS has no affinity control).
colmat-next revision `00e48c9575e272853510a1635369df6f6c271ddd`, colmat-rs revision `55bf149f2270cbb0434610b5b892678ae1d982ad`; `rustc 1.96.0`.

The first published run with the records of the second rule of #272 (`OWN_RULE` in `driver-bench/predict.py`): `BENCH_PREDICT=1 driver-bench/run.sh`, defaults otherwise, one run, started 2026-12-29T03:09:48Z, about 11 min 24 s.

- Idle check: the process list and the load were looked at a few minutes before the start, and nothing heavy ran. All binaries were built before. The progress of the run was read once from its files while it ran (set 2); nothing else watched the host.
- **CPU frequency: not recorded (no MHz min / median / max).** The harness has no frequency sampler, and macOS gives none without root. The run does not show at which clock its cells were timed.
- Input cases: `llt` and `lu`, f64, column-major with `col_stride = n`, one thread, n = 16, 24, 32, 48, 64, 96, 128, 192, 256: 18 cells, 3 sets each. One fixed input per cell, the same for both libraries (`driver-bench/common.rs`).
- Flags in `summary.md`: a cell is flagged (`yes`) when the [min, max] of its 3 per-set measured medians and the [min, max] of its 3 per-set predictions do not overlap. By the second rule 17 of the 18 cells are flagged, all but `llt` at n = 24.
- The orders of the own-time term (n = 16, 24, 32, 48) were chosen after the split of colmat-benchmark#364 had been seen. An unpublished run of 2026-12-24 used the same orders; after it, the replay's overhead was added to the own time and taken out of the kernels, and the timing of the copy that restores an operand was changed. The rule was not changed after this run.
- The own-time term is too large at most of the orders that check it (last table of `summary.md`), so the residual of the second rule is too small there by as much.
- `samples.jsonl.gz` and `components/` are the run's own files; `summary.md` and `manifest.json` are as `run.sh` wrote them. `python3 driver-bench/summarize.py <this directory>` gives `summary.md` again.
- The timer ticks in 41.7 ns steps and a driver sample is one call: the second rule's residuals of `llt` at n = 16 to 32 are below one tick.

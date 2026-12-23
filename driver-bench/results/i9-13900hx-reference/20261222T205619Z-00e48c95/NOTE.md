harness `192469fa95d1dfacdf31350cc32e61dafdbb2eb6` (`dirty: false`); host Intel Core i9-13900HX (`minisforum`, `nproc = 24`); governor `powersave`; load average `3.28, 1.53, 0.77` at start, `1.47, 1.36, 0.92` at end; unpinned.
colmat-next revision `00e48c9575e272853510a1635369df6f6c271ddd`.

**Outside the recomputable record.** The samples and the per-set F2 and kernel records of this run are not in the repository, so no number here (measured, predicted, residual, flag, F2) can be recomputed or checked. They are not measured cells, have no publishable status, and serve only as an indication.

**参考値 (reference only): every row in this directory.** Shared host under other load; `x86_64+avx2+fma` (no AVX-512 on this Raptor Lake CPU).

- `manifest.json` and `summary.md` are as `BENCH_PREDICT=1 driver-bench/run.sh` wrote them, built with `CARGO_BUILD_JOBS=4`, `OMP_NUM_THREADS=4`.
- Combination rule is provisional, pending #272: outermost calls only, F2 `plan` per call, one `check` per factorization (`gemm` order 1, standing in for the stack check), order-1 `run` excluded.
- `calls.tsv` lists every call with its shape (`driver order role primitive m n k flag rs cs start end len`).
- `calls.tsv` and the call counts derived from it are the only part that can be checked from the tree.

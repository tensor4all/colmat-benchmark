colmat-next revision: 00e48c9575e272853510a1635369df6f6c271ddd

**参考値 (reference only): Intel Core i9-13900HX (`x86_64+avx2+fma`; no AVX-512 on this Raptor Lake CPU), host `minisforum`, `nproc = 24`, shared host under other load (load average `3.28, 1.53, 0.77` at start; `1.47, 1.36, 0.92` at end), `powersave` governor, unpinned.**

- `manifest.json` and `summary.md` are as `BENCH_PREDICT=1 driver-bench/run.sh` wrote them at harness `192469fa95d1dfacdf31350cc32e61dafdbb2eb6` (`dirty: false`), built with `CARGO_BUILD_JOBS=4`, `OMP_NUM_THREADS=4`.
- Combination rule is provisional (waiting for the core lead's answer on #272): outermost calls only (`COUNTED_ROLE = "top"`), F2 `plan` per call, one `check` per factorization, order-1 `run` excluded.
- `calls.tsv` lists every call with its shape (`driver order role primitive m n k flag rs cs start end len`). `samples.jsonl` and the per-set F2 and kernel records are not committed.

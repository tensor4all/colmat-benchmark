# `gemm-nano-gate-438` Measurement (`colmat-rs#438`)

- Measured `colmat-rs` revision: `eaa613cc0d7001742d7e2ae053f2e42dcc994712`
- Upstream `faer` baseline: `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- Route-probe `colmat-next-rs` revision (`next-probes/src/bin/probe_s1.rs`): `00e48c9575e272853510a1635369df6f6c271ddd`
- Campaign path on `evo2`: `<home>/work/p127.2-nano-gemm-r2/`
- Profile: `evo2-zen5-16c-smt-off` (AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT off, boost=0, governor=performance, 3.0 GHz cap, `-C target-cpu=default`)
- Protocol: `f64`, column-major (`order=f`), 1 thread (`Par::Seq`), `alpha=1.0`, `Accum::Replace`, `--prime-ms 250 --reps 25 --aa 5 --statistic best`, `PINNED_RETRIES=8`, measured CPU `8` / observer `0-7`.
- One cell per `sbatch --exclusive` job on `evo2` partition `perf`.

## Per-cell timings and observed routes

| colmat_sha | job_id | host | family | m | k | n | vol | expected_gate | probe_s1_route | colmat best ns/call | colmat best ns/row | colmat med ns/row | faer best ns/row | colmat/faer | MHz min/med/max | kHz min/med/max | guard |
|---|---:|---|---|---:|---:|---:|---:|---|---|---:|---:|---:|---:|---:|---|---|---|
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1398` | `EVO-X2` | `A` | 256 | 2 | 2 | 1024 | `nano_gemm` | `nano_gemm` | `230.000` | `0.898438` | `0.898438` | `0.859375` | `1.0455` | `2971.519 / 2980.625 / 2993.453` | `2971519 / 2980625 / 2993453` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1399` | `EVO-X2` | `A` | 1024 | 2 | 2 | 4096 | `nano_gemm` | `nano_gemm` | `730.000` | `0.712891` | `0.712891` | `0.703125` | `1.0139` | `2968.286 / 2989.517 / 2996.932` | `2968286 / 2989517 / 2996932` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1400` | `EVO-X2` | `A` | 1025 | 2 | 2 | 4100 | `general` | `x86_avx512` | `460.000` | `0.448780` | `0.448780` | `0.409756` | `1.0952` | `2983.281 / 2985.799 / 2994.769` | `2983281 / 2985799 / 2994769` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1401` | `EVO-X2` | `A` | 4096 | 2 | 2 | 16384 | `general` | `x86_avx512` | `1880.000` | `0.458984` | `0.466309` | `0.429688` | `1.0682` | `2982.350 / 2984.862 / 2990.771` | `2982350 / 2984862 / 2990771` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1402` | `EVO-X2` | `B` | 256 | 2 | 3 | 1536 | `nano_gemm` | `nano_gemm` | `260.000` | `1.015625` | `1.054688` | `1.015625` | `1.0000` | `2981.213 / 2986.022 / 2991.413` | `2981213 / 2986022 / 2991413` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1403` | `EVO-X2` | `B` | 682 | 2 | 3 | 4092 | `nano_gemm` | `nano_gemm` | `619.000` | `0.907625` | `0.922287` | `0.907625` | `1.0000` | `2977.859 / 2985.200 / 2992.589` | `2977859 / 2985200 / 2992589` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1404` | `EVO-X2` | `B` | 683 | 2 | 3 | 4098 | `general` | `x86_avx512` | `380.000` | `0.556369` | `0.571010` | `0.527086` | `1.0556` | `2982.668 / 2985.510 / 2993.085` | `2982668 / 2985510 / 2993085` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1405` | `EVO-X2` | `B` | 1024 | 2 | 3 | 6144 | `general` | `x86_avx512` | `530.000` | `0.517578` | `0.517578` | `0.478516` | `1.0816` | `2978.956 / 2985.924 / 2993.993` | `2978956 / 2985924 / 2993993` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1406` | `EVO-X2` | `B` | 1025 | 2 | 3 | 6150 | `general` | `x86_avx512` | `510.000` | `0.497561` | `0.507317` | `0.468293` | `1.0625` | `2981.253 / 2985.434 / 2990.850` | `2981253 / 2985434 / 2990850` | `True` |
| `eaa613cc0d7001742d7e2ae053f2e42dcc994712` | `1407` | `EVO-X2` | `B` | 4096 | 2 | 3 | 24576 | `general` | `x86_avx512` | `2220.000` | `0.541992` | `0.563965` | `0.510254` | `1.0622` | `2975.161 / 2984.359 / 2990.293` | `2975161 / 2984359 / 2990293` | `True` |

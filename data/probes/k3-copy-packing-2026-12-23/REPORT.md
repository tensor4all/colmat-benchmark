# K3 copy and packing kernels on evo2 (#340)

28 of 28 declared grid cells recorded. `pack_b` is not measured: `t4a-private-gemm-x86` exposes no
public `pack_rhs` hook.

## Run

- Host: evo2 (`EVO-X2`), AMD Ryzen AI MAX+ 395, x86_64, nproc 16, SMT off.
- Profile `evo2-zen5-16c-smt-off`: 1 thread on CPU 0 (`allocated` placement), observer CPUs 8-15.
- Governor `performance`, boost 0, `scaling_max_freq` 3000000 kHz (checked by `probe.sbatch` before
  and after each job).
- Active-core frequency (peak per record): 2974-2989 MHz; floor 2850 MHz. Lowest and highest raw
  reading in an accepted window: 2950 and 2991 MHz.
- Harness `a9bd7a0b`, colmat-next-rs `00e48c95`, rustc 1.100.0, default target CPU. One binary for
  all records (`binary_sha256` `a7915d4b…`).
- Runner: `scripts/evo2/probe.sbatch K3-copy-packing -- --targets <p> --shapes <MxN>`, partition
  `perf`, `--exclusive`.

## Jobs

One Slurm job per (primitive, shape); the producer has no order filter, so the column-major and
row-major cells of a shape share a job.

| primitive | shapes | Slurm jobs, in shape order |
|---|---|---|
| `layout_copy` | 16, 32, 64, 256, 512, 1024 (square) | 1411, 1437, 1438, 1439, 1440, 1441 |
| `tri_copy` | 16, 32, 64, 256, 512, 1024 (square) | 1442, 1443, 1444, 1445, 1446, 1447 |
| `stage_rhs` | 16x32, 32x32, 64x64, 128x64 | 1448, 1449, 1450, 1451 |

Job 1409 (first pilot, `layout_copy` 16) produced no record: the wrapper's idle gate found the host
busy in all 3 attempts (exit 75). It was resubmitted as 1411.

## Foreign load

No record comes from a window in which `pinned.sh` saw foreign load: 0 busy pre-checks and 0
rejected attempts in all 16 jobs. The wrapper's job-level idle gate, which runs before the build,
saw busy CPUs and waited in jobs 1411 (2 attempts), 1438 (2) and 1447 (1).

## Files

- `records/K3-copy-packing.jsonl`: the 28 `colmat-probe/1` records.
- `cells.csv`: one line per record (median, IQR, minimum, spread of the 5 set medians, frequency).

Times are nanoseconds per measured operation: one copy for `layout_copy` and `tri_copy`, and for
`stage_rhs` the whole `MatMut::copy_from` round trip. The largest spread of set medians is 6.1 % of
the median (`tri_copy` 16x16, column-major).

# Copy-pattern probe for strided-perm cost constants (strided-rs#599)

Harness-only probe that measures three copy shapes for the shared
`strided-perm` copy-cost constants:

| pattern | shape |
|---|---|
| `contiguous` | unit-stride copy of 8-byte elements |
| `one-element-run` | strided source copy with explicit `run_len_elements = 1` (source stride 2 elements by default) |
| `transpose` | 2-D transpose copy, source row-major row direction → destination column stride, on a non-square matrix so it cannot collapse to memcpy |

Files:

- `scripts/probe_perm_copy.py` — producer, quiet-host guard, per-cell `scaling_cur_freq`
  sampling, build and record schema (`strided-perm-copy-probe/1`, one JSON object per cell).
- `fbench/src/bin/probe_perm_copy.rs` — standalone Rust timing binary (built with plain
  `rustc`, no fbench/colmat dependency), with correctness checks and `--self-test`.

Default payload sizes are 64 KiB, 256 KiB, 512 KiB, 2 MiB, 8 MiB and 32 MiB (`--sizes-bytes`
overrides, bytes or K/M/G suffix). Default reps are 11; `--target-cpu` passes an explicit rustc
target (for example `x86-64-v4` for AVX-512 or `x86-64-v3` for AVX2); `native` is refused.

The guard refuses records unless every online CPU has governor `performance`, boost/turbo is
off, and `scaling_cur_freq` is readable. `--dry-run` uses a tiny payload with one rep, waives the
guard refusal, and marks every row `dry_run: true, measurement: false`; dry-run values are never
measurements. `--host-root` is for fixture tests only: a non-dry, non-self-test invocation with
`--host-root` other than `/` is rejected with exit code 2 and writes no records, and the effective
`host_root` is recorded in the manifest and every row. Raw data, logs and the built binary go under
`~/work/strided-perm-costs-<date>/` on the measuring host (worker slots and the checkout are
refused).

`--record-mode unrecorded-cpufreq` (or `PROBE_PERM_COPY_RECORD_MODE=unrecorded-cpufreq`) is an
explicit opt-in for a host with no cpufreq sysfs, such as an ohtaka CPU node. It is refused with
exit code 2 on any host that exposes cpufreq sysfs, and the default `guarded` mode is unchanged.
Rows written in this mode carry the literal field `cpufreq: unrecorded (boost state unknown)`,
`host`, `partition`, `nproc` and the full 40-hex `harness_sha`, plus `/proc/cpuinfo` `cpu MHz`
samples taken at the start and end of each cell (`mhz_start`, `mhz_end`).

A full `--self-test` needs Python 3, `rustc` (unless supplying `--binary`), and an
`objdump` or `llvm-objdump` that can disassemble the binary's format (GNU objdump
on Linux, or a Mach-O-capable objdump on macOS). Without usable disassembly it
prints an explicit skip and still runs the guard fixtures. Measurements target
Linux; both measurement and dry-run invocations require the disassembly check to pass.

```sh
python3 scripts/probe_perm_copy.py --self-test
python3 scripts/probe_perm_copy.py --dry-run
python3 scripts/probe_perm_copy.py --target-cpu x86-64-v4 --reps 11 \
  --sizes-bytes 65536,262144,524288,2097152,8388608,33554432
```

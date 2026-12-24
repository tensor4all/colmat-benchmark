# Collaborator probe collection (`colmat-probe collect`)

This is the one-command Linux probe run of
[`colmat-benchmark#274`](https://github.com/tensor4all/colmat-benchmark/issues/274). It produces
one inspectable file for a host class we do not have; the maintainers use it to test the shipped
policy and, only when the evidence justifies it, propose a reviewed Rust default. **Keeping the
existing default is a successful result.** Nothing is uploaded automatically; you choose whether
to share the file.

Linux only: macOS keeps its hand-set rules and provider defaults. The run needs no root, no
`sudo`, no `numactl`, and no Slurm allocation. It uses `sched_setaffinity` and first-touch memory
placement, samples frequency and cycle counters beside the time, orders arms ABBA/rotate, checks
for idle before and during the run, and pauses under load.

## Run it

```bash
cargo run --release -p colmat-probe -- collect --plan --sets core,tables
cargo run --release -p colmat-probe -- collect --sets core,tables --out ./probe-run
```

`--sets` selects complete measurement sets. Each set is the unit of resume and import:

| Set | What it measures |
|---|---|
| `core` | counting route, F2 fixed cost, K1 register tile, T1 team sync inside one L3 domain, M machine state; for colmat-next-rs, F1 driver call counts, the F2 per-call grid and the K2 leaf kernels |
| `tables` | B1 packing rule (and pack-auto / pack-always / pack-never), B2 stride sensitivity, S2 kernel route (and colmat-next-rs forced kernels), T3 forced-width sweep, primitive curves |
| `drivers` | V whole-driver validation: LLT and LU f64 for colmat-rs and colmat-next-rs, QR/eigh/SVD for colmat-rs; D driver constants one at a time |
| `placement` | T1 across L3 domains/NUMA nodes/sockets, T4 placement, T4p placement policy; skipped on a host with one L3 domain |
| `contention` | T1c team sync under synthetic shared/oversubscribed load; runs last and is exempt from the idle gate |
| `repeat` | a second pass over representative cells |

The colmat-next-rs cells and the packing override are measured on one thread.

## The external producers

colmat-next-rs patches `t4a-gemm` to a git revision, which in this workspace would also change the
colmat baseline `collect` links. So before measuring anything, `collect` (also with `--plan`) builds
`next-probes/` and, on x86-64, `b1-probe/` with `cargo build --release --locked`, then runs those
executables pinned to the measured CPU. This needs the checkout, `cargo` and network access for the
first build. The revisions are `pins/colmat-next.rev` (checked against `next-probes/Cargo.lock`) and
the t4a-private-gemm-x86 revision in `b1-probe/Cargo.lock`; the bundle records both, and the digest
of each executable (`producer_binaries`).

On a host without AVX-512 the forced AVX-512 cells are listed in `skipped_cells`; without AVX2 the
forced-kernel and packing-override cells are. K3 is not collected yet.

A run is defined by what it measures, not by a promised time budget. `collect --plan` prints, per
set, the number of cells and an estimate of the seconds from a short calibration on this host; the
estimate is only a guide and is updated as sets finish. `--resume` skips every completed set and
resumes the unfinished one:

```bash
cargo run --release -p colmat-probe -- collect --sets core,tables,drivers --out ./probe-run --resume
```

`collect --show --out ./probe-run` (or `--bundle FILE`) prints the bundle metadata before you send
it. If a set cannot run on the build/host (for example a producer-pending grid), the bundle records
the skipped cells and the reason instead of silently dropping them.

## What it records

The output is one file `probe-<hostclass>-<date>.tar.zst` containing:

- `bundle.json` (`schema: colmat-probe/1`, `kind: collect-bundle`, content digest, host class,
  requested/completed sets, skipped cells with reasons, self-check, collector and measured
  revisions, toolchain, binary and producer sha256); the manifest fields are covered by the content digest;
- `records.jsonl`: `colmat-probe/1` records (`scripts/probe_record.py`), each also validated
  against its declared `colmat-probe-grid/1` grid in `grids/<id>.yaml`;
- per-candidate samples, timings (median, IQR, min, repetition medians, sample count, order),
  frequency samples, cycle counters, correctness residuals and placement (CPUs, L3 domain, NUMA
  node, socket).

**Privacy.** The bundle carries the CPU model, caches, topology, OS and kernel version, and
toolchain only. It contains no host name, user name, path or credential in any member, metadata,
log or filename, and it ships no raw per-set checkpoint files (`sets/` is not a bundle member). A
topology override for a mis-detected machine can be supplied with `--topology FILE` (JSON with
`sockets`, `nodes`, `l3_domains`, `cores` and optional `allowed_cpus`).

## Send it back

Attach the single `.tar.zst` file to the issue or open a PR with it; do not upload it anywhere
automatically. Maintainers validate and import it offline:

```bash
python3 scripts/probe_import.py validate probe-<hostclass>-<date>.tar.zst
python3 scripts/probe_import.py import   probe-<hostclass>-<date>.tar.zst --store ./probe-store
python3 scripts/probe_import.py replay   probe-<hostclass>-<date>.tar.zst --out ./replay
python3 scripts/probe_import.py holdout  probe-<hostclass>-<date>.tar.zst
python3 scripts/probe_import.py candidate probe-<hostclass>-<date>.tar.zst --out ./candidate.json
```

Import keeps the original file by content digest, records its retrieval reference, completed sets
and validation status, and retains per-candidate samples and skipped-cell reasons. Re-importing
identical data does not increase its weight. Incomplete sets, failed checks, discarded runs and
noisy comparisons cannot select a winner. `candidate` produces a deterministic candidate table and
a diff (or an explicit `no-change` result when the shipped default wins); an unseen host, an
incomplete set, an idle/self-check failure or a missing independent-host evaluation pins the
decision to `no-change` and keeps the default.

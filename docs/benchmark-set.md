# The benchmark set

This file is the definition of what the campaign measures and of when it is done. It is the source of
truth; [#156](https://github.com/tensor4all/colmat-benchmark/issues/156) is its history. A change to the
set is a change to this file, in a PR.

## The set

Two vendors, three hosts. The vendor arms follow the host's CPU.

| host (profile) | CPU | vendor arm | thread rows | suites (`suite_id`) |
|---|---|---|---|---|
| `evo2` (`evo2-zen5-16c`) | Ryzen AI MAX+ 395 (Zen 5) | OpenBLAS, MKL, AOCL | 1, 4, 8, 16† | `small` (`colmat-kernels`) only |
| `ohtaka-cpu` | 2× EPYC 7702 (Zen 2) | OpenBLAS | 1, 16, 32, 64, 128† | `small` (`faer-kernels-ohtaka-small`), `large` (`faer-kernels-ohtaka-large`), `c64` (`faer-kernels-ohtaka-c64`) |
| `ohtaka-fat` | 4× Xeon Platinum 8280 (Cascade Lake) | **MKL only** | 16, 32, 64, 112† | `small`, `large`, `c64` (the same three suites as `ohtaka-cpu`, at fat's own thread rows) |

† The top thread row measures every core, so no CPU is left to observe it: `evo2`'s 16T row (declared in
`campaign_toolkit/profiles/evo2-zen5-16c.yaml`, which also needs SMT off for that run), `ohtaka-cpu`'s 128T and
`ohtaka-fat`'s 112T (declared in `benchmarks/profiles.yaml`). Each is recorded as "observer unavailable".

Not in the set: `colmat-kernels-large` on `evo2` (its pages exist at the current pin; they neither complete
nor block the set), the four chunk suites `faer-kernels-ohtaka-fat-gemm`, `-qr`, `-factor` and `-xlarge`
(`gemm`, `qr` and `factor` were recorded as 30-minute debug-queue runs; `xlarge` is sized for a 12 h limit; they stay in the repository as documentation of the 4096/8192 tier and are
not campaign pages), `keyaki-64` and `keyaki-64-os-shared` (retired, [`keyaki-retired.md`](keyaki-retired.md)), `zen5-cpu`
(retired, [`zen5-cpu-retired.md`](zen5-cpu-retired.md)), and the declared-but-unmeasured `zen2-cpu`,
`zen2-64-smt-off` and `minisforum-p-core`. Thread rows and suite membership live in the profile and suite
declarations; this table says which of them count.

## Rules

1. **Vendor arms follow the CPU.** On AMD, all three libraries are ones a user may link: AOCL is AMD's own build,
   MKL is what downstream stacks pull in, OpenBLAS is the reference. `evo2` therefore runs all three, each a
   binary and an arm page of its own. On Intel, MKL is what a user links, so `ohtaka-fat` is **MKL only**.
   A page recorded with an arm the table does not list for a host is outside the set.
   **`ohtaka-cpu` is OpenBLAS-only as a budget decision** (128 cores × three arms × three suites), **not a
   principle**. Adding MKL and AOCL there is revisitable; it is a change to this table.
2. **No cross-vendor ratio is published.** A page compares colmat with one library on one host. A figure
   that divides an Intel-host result by an AMD-host result is not a measurement.
3. **Thread rows are the profile's declared rows.** A suite does not invent its own: it may restate or re-scope a
   profile's rows (`profile_threads`, `cpu_sets`), and every row it records is one the profile declares.
4. **A suite is complete when its measured families are covered at every declared thread row on at least one host
   of each vendor.** AMD is covered by the `small` suites on `evo2` and `ohtaka-cpu`; Intel by the three
   `ohtaka-fat` suites. "Measured families" excludes the families the harness records as `skipped` for every arm
   (`eig`, `upgrade_factor`). `evo2`'s 16T row is recorded with SMT off, so it may come from a separate run of the
   suite; the `coverage` column of `result/INDEX.md` says what a page actually covers.
5. **`evo2` is the one host where the full rotation, colmat / faer / vendor, is answerable on one machine.** Its
   three arms give the upstream faer row; the one-arm hosts (`ohtaka-cpu`, `ohtaka-fat`) do not measure it
   (`--aa 2` needs a 2-row arm), so they answer "colmat versus the vendor" only.

## Done

Seven pages, each under `result/<profile>/<suite>/` (for `evo2`, `result/evo2-zen5-16c/`) **at the current pin** (`pins/colmat.rev`), each with a
`timing policy` line reading the frozen v2 settings (`median of 5 reps, priming 250 ms`,
[`protocol-v2-baseline.md`](protocol-v2-baseline.md)), and each with a `result/INDEX.md` row that is not `missing`.
`evo2` `small` counts as one page and is complete only when every arm of the table (three) has its row.

1. `evo2` · `small` (OpenBLAS, MKL, AOCL)
2. `ohtaka-cpu` · `small`
3. `ohtaka-cpu` · `large`
4. `ohtaka-cpu` · `c64`
5. `ohtaka-fat` · `small` (MKL)
6. `ohtaka-fat` · `large` (MKL)
7. `ohtaka-fat` · `c64` (MKL)

## What does not count

Cells recorded below the frozen timing baseline, however many there are. This covers the `ohtaka-fat`
runs of 2026-11-22 (`gemm`, `qr`, `factor`; `median of 3 reps, priming 100 ms`; chunk suites, so also outside the set) and every other page at an
earlier pin. They stay as history in `result/HISTORY.md` and are not re-labelled to fit. A page that is
merely at the frozen settings but at an older pin does not count either.

## Work this implies

The three `ohtaka-fat` suites do not exist yet. They reuse the `ohtaka-cpu` shape grids with fat's thread rows
(16, 32, 64, 112), MKL as the only arm.

- **Bind, do not copy, if possible.** The tooling supports it: a suite may list several profiles in
  `optional_profiles`, and `profile_threads` plus a `cpu_sets` mapping give each profile its own thread budgets
  (`colmat-kernels` already does this for `evo2-zen5-16c`; `campaign_toolkit.declarations` checks it). So
  `ohtaka-fat` can be added to `faer-kernels-ohtaka-small`, `-large` and `-c64` with
  `profile_threads: {ohtaka-fat: [16, 32, 64, 112]}`, in place of three new files
  (`faer-kernels-ohtaka-fat-small/-large/-c64`). One copy of each grid cannot disagree with itself.
  Caveats found in the declarations: the arm is chosen at record time, not by the suite (both arms are declared),
  so "MKL only" stays a recording rule; and the suite's prose (`description`, `known_blind_spots`) is suite-wide.
- **Host-correct notes are required either way.** The L3 note in `faer-kernels-ohtaka-small` ("NOT L3-LOCAL ... 4
  CPUs each, 32 of them") describes a 32-domain Zen 2 node and is false on four 28-core Cascade Lake sockets (one
  39424 KiB L3 per socket, 28 CPUs). The same holds for its cpufreq, "2 sockets, 8 NUMA nodes", "No MKL arm" and
  128T notes. Binding a suite to fat means making those `known_blind_spots` entries host-neutral or per-profile; if the suite cannot
  carry per-profile notes, that is the argument for separate `-fat-` files.

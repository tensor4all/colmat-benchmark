# The benchmark set

This file is the definition of what the campaign measures and of when it is done. It is the source of
truth; [#156](https://github.com/tensor4all/colmat-benchmark/issues/156) is its history. A change to the
set is a change to this file, in a PR.

## The set

Two vendors, three hosts. The vendor arms follow the host's CPU.

| host (profile) | CPU | vendor arm | thread rows | suites (`suite_id`) |
|---|---|---|---|---|
| `evo2` (`evo2-zen5-16c`) | Ryzen AI MAX+ 395 (Zen 5) | OpenBLAS, MKL | 1, 4, 8, 16 | `small` (`colmat-kernels`) |
| `ohtaka-cpu` | 2× EPYC 7702 (Zen 2) | OpenBLAS | 1, 16, 32, 64, 128† | `small` (`faer-kernels-ohtaka-small`), `large` (`faer-kernels-ohtaka-large`), `c64` (`faer-kernels-ohtaka-c64`) |
| `ohtaka-fat` | 4× Xeon Platinum 8280 (Cascade Lake) | **MKL only** | 16, 32, 64, 112† | `gemm`, `qr`, `factor`, `xlarge` (`faer-kernels-ohtaka-fat-<suite>`) |

† The top thread row measures every core, so no CPU is left to observe it. It is declared per row in
`benchmarks/profiles.yaml` and recorded as "observer unavailable".

Not in the set: `keyaki-64` and `keyaki-64-os-shared` (retired, [`keyaki-retired.md`](keyaki-retired.md)), `zen5-cpu`
(retired, [`zen5-cpu-retired.md`](zen5-cpu-retired.md)), and the declared-but-unmeasured `zen2-cpu`,
`zen2-64-smt-off` and `minisforum-p-core`. Thread rows and suite membership live in the profile and suite
declarations; this table says which of them count.

## Rules

1. **Vendor arms follow the CPU.** On AMD, both OpenBLAS and MKL are libraries a user may link, so `evo2` runs
   both, each a binary and a page of its own. On Intel, MKL is what a user links, so `ohtaka-fat` is **MKL only**.
   **AOCL is not in the set**: it exists only as the smoke arm of
   [`aocl-smoke-20261119.md`](aocl-smoke-20261119.md). A page recorded with an arm the table does not list for a
   host (including the AOCL pages on `evo2`) is outside the set: it neither completes nor blocks it.
   **`ohtaka-cpu` is OpenBLAS-only as a budget decision** (128 cores × two arms × three suites), **not a
   principle**. Adding MKL there is revisitable; it is a change to this table.
2. **No cross-vendor ratio is published.** A page compares colmat with one library on one host. A figure
   that divides an Intel-host result by an AMD-host result is not a measurement.
3. **Thread rows are the profile's declared rows.** A suite does not choose its own; a row that is not
   declared is not recorded.
4. **A suite is complete when its families are covered at every declared thread row on at least one host
   of each vendor.** AMD is covered by the `small` suites on `evo2` and `ohtaka-cpu`; Intel only by the four
   `ohtaka-fat` suites.
5. **`evo2` is the one host where "colmat versus faer versus the vendor" is answerable on one machine.** Two arms
   give the upstream faer row the three-engine rotation needs; the one-arm hosts (`ohtaka-cpu`, `ohtaka-fat`) do
   not measure it (`--aa 2` needs a 2-row arm), so they answer "colmat versus the vendor" only.

## Done

Eight host × suite cells, each under `result/<host>/<suite>/` **at the current pin** (`pins/colmat.rev`), each a page (for `evo2`
`small`, one page per arm: two) with a
`timing policy` line reading the frozen v2 settings (`median of 5 reps, priming 250 ms`,
[`protocol-v2-baseline.md`](protocol-v2-baseline.md)), and each with a `result/INDEX.md` row that is not `missing`:

1. `evo2` · `small` (OpenBLAS and MKL pages)
2. `ohtaka-cpu` · `small`
3. `ohtaka-cpu` · `large`
4. `ohtaka-cpu` · `c64`
5. `ohtaka-fat` · `gemm`
6. `ohtaka-fat` · `qr`
7. `ohtaka-fat` · `factor`
8. `ohtaka-fat` · `xlarge`

## What does not count

Cells recorded below the frozen timing baseline, however many there are. This covers the `ohtaka-fat`
runs of 2026-11-22 (`gemm`, `qr`, `factor`; `median of 3 reps, priming 100 ms`) and every other page at an
earlier pin. They stay as history in `result/HISTORY.md` and are not re-labelled to fit. A page that is
merely at the frozen settings but at an older pin does not count either.

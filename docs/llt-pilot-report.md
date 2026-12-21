# LLT block-size pilot report (#274)

This is the first integration case of
[`colmat-benchmark#274`](https://github.com/tensor4all/colmat-benchmark/issues/274): whether L2
capacity and panel footprint explain the LLT block choice on one thread (f64, `D-driver-constants`,
`LltParams::block_size` swept over 16/32/64/128 with every other constant held fixed).

## Inputs and hosts

- **Training host:** `x86_64-avx512-amd-ryzen-ai-9-hx-470-w-radeon-890m` (AMD Ryzen AI 9 HX 470,
  Zen 5/Zen 5c mobile APU). The fixed-input fixture bundle is
  `tests/fixtures/collect/llt-pilot-training.tar.zst` (digest
  `4d14fa2854af4f6f614f34b32a0aa3efe2a254d0452c739ab0eb3cb739b9096b`), produced by the unprivileged
  `colmat-probe collect --sets drivers` path on the baseline `colmat 0.35.0` build.
- **Held-out host:** `evo2` (`x86_64-avx512-amd-ryzen-ai-max-395-w-radeon-8060s`, 32 MiB L3
  domains, single socket). No evo2 `drivers` run is available from the slot that prepared this
  report; the lead's evo2/ohtaka runs supply it. The held-out host therefore currently has **0
  validation cells** and is an unresolved case, not a silent pass.

## Validation coverage

| Host | Role | Sizes (n) | Blocks | Cells | Notes |
|---|---|---|---|---|---|
| evo (Ryzen AI 9 HX 470) | training | 64, 256 | 16, 32, 64, 128 | 8 | f64, 1 thread, LLT only; residual checked |
| evo2 (Ryzen AI MAX+ 395) | held-out | — | — | 0 | pending lead run; no claim made |

The measured training medians (ns) are (full measured `colmat` revision first):

| revision | n | block 16 | block 32 (default) | block 64 | block 128 |
|---|---|---|---|---|---|
| 7b9ad9af145a9ee61eff22def10fdc9453562398 | 64 | 10340 | 10910 | 10470 | 10560 |
| 7b9ad9af145a9ee61eff22def10fdc9453562398 | 256 | 187610 | 183973 | 180276 | 180406 |

At n = 64 the default block 32 is within about 6 % of the fastest measured block, and at n = 256
all four blocks are within about 4 % (IQRs of a few thousand ns at n = 256). The differences are
at the noise margin and do not identify a cache-boundary optimum.

## Unresolved cases

- No held-out host (`evo2`, and the multi-socket `ohtaka`) LLT sweep in this slot; the cache
  boundary predicted from 32 MiB L3 / larger L2 cannot be tested here.
- Only `f64`, one thread and LLT block size were measured. LU recursion threshold, QR panel width,
  SVD/EVD switch points and team widths are out of this pilot's scope.
- `colmat-next-rs` is not linked in the baseline `collect` build, so the candidate/baseline driver
  comparison (V) records `colmat-rs` only and lists `colmat-next` as a skipped cell.

## Proposed diff / decision

**Decision: no change; retain the shipped default.** The training evidence does not show a
consistent win beyond noise for any block size, and the held-out host has no evidence yet. The
candidate-table generator (`scripts/probe_import.py candidate`) reproduces the training fixture
byte for byte and reports a `no-change` diff when the default wins; no Rust table exception is
proposed. Once the evo2/ohtaka `drivers` bundles exist, the same command re-evaluates the default
against the held-out host before any default change is considered.

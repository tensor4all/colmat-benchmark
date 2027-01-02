# p467.1: `tensor4all/colmat-rs#532` (Closes `#40`, row-split repair) on keyaki

Three-arm keyaki scaling verification (`householder_apply`, `linalg-tall`, `order=f`) comparing:

- **baseline** (column-only): `6a3d1a0b4e7421d7ce98393b365f69a30c4f912f` (reused 19149 binary `9a79a254716d499b7dad1cfe3cbca4f30ee976b74546fb130cb57a2956531d42`, lock `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`)
- **main** (row-split): `1e5771e63b0e86a581743ff19c12836ff6454781` (reused 19149 binary `3fc2c1d6101d44c8b027da7a644a48b4f3a53bbcd9dc95b11dc84376b5e629e4`, lock `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`)
- **branch** (`perf/40-row-split-task-limit`, PR `#532`): measured commit `4f3bd8da57a2558d0593d9066ec1eba14343ad4e` (built in job `19169`, `fbench-branch` sha256 `f090597301f9667dc3d64432784e40614ec8cabb921e06af07cfa02dc3e0047a`, lock `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`, build time `402s`)
- **upstream faer** (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- **harness** (`colmat-benchmark`): `bcc3c8086d659fb5485741ed7e9e37ce4ba03b2e`
- **toolkit** (`campaign-toolkit`, pinned by harness `requirements.txt`): `6ec21845029aa16175571ac07501bbb1abbbc5e3`

Merge gate: no cell > 3% slower than column-only baseline `6a3d1a0b`, and `16384x256` keeps its win.

> **Measured commit vs PR `#532` head (`4f3bd8da..7de57a46`):**
> The measured commit in job `19169` is `4f3bd8da57a2558d0593d9066ec1eba14343ad4e`.
> PR `#532` head `7de57a46e827efb5c5f5112546cf194fa1229cf1` (`fix(householder): guard row-split team tests with threadteam and qualify uninit docs`) is **identical for the measured code** (tests and docs only; verified by `git diff 4f3bd8da57a2558d0593d9066ec1eba14343ad4e..7de57a46e827efb5c5f5112546cf194fa1229cf1`):
> - `CHANGELOG.md`, `PATCHSET.md`, `docs/worklogs/2026-12-22-householder-apply-basis-traffic-40.md`: Markdown documentation only.
> - `faer/src/linalg/householder.rs`: changes exclusively inside `#[cfg(test)] mod gate_tests` (`#[cfg(all(feature = "rayon", feature = "std", feature = "threadteam"))]` on 5 test functions, removal of a redundant inner `#[cfg(feature = "threadteam")]`, and a comment clarification).
> - `faer/src/utils/cost.rs`: changes exclusively inside `#[cfg(not(feature = "threadteam"))]` (`let _ = (sections, w);`), compiled out under this build (`BUILD_TEAM_API=threadteam`, `BUILD_FEATURES=fbench/link-openblas,fbench/fork-par-shape,fbench/fork-team,fbench/fork-sylvester`).
> No runtime code changes when `threadteam` is enabled.

## Grid and Build Recipe

- Host: `keyaki` (`keyaki-zen2-60c-smt-off`, `-p cpu -w keyaki -n 1 -c 60 -t 45 --nice=14500`, class A)
- Family / regime / order: `householder_apply` / `linalg-tall` / `f` only
- Shapes: `4096x96`, `4096x256`, `16384x256`
- Dtypes: `f64`, `c64`
- Variants: `block`, `sequence`
- Threads: `16`, `32`, `60` (36 cells total)
- Backends: `colmat`, `faer` (control), `lapack-openblas`
- Interleaving: 3 rounds `(baseline, main, branch)` / `(branch, main, baseline)` / `(baseline, main, branch)`, `reps=5`, `prime_ms=250`
- Build recipe (exact 19149 recipe, executed inside the class A job with `CARGO_BUILD_JOBS=48`):
  `BENCH_VENDOR=openblas src/harness/scripts/build_for_faer_rev.sh --checkout "$PWD/src/colmat-branch" --upstream "$PWD/src/upstream-faer" --vendor openblas --out "$PWD/build/pin-openblas-branch.env" --bin fbench --target-cpu default --target-features default`
  Records `results/binaries_sha256.tsv` and `results/pin-openblas-branch.env`.

## Pre-submit Source Check (`submit.sh`)

`submit.sh` runs the recorder's own v2 clean-source check (`campaign_toolkit.record_run.toolkit_identity` and `campaign_toolkit.record_run.harness_source_state`) on `$WORK/src/toolkit` and `$WORK/src/harness` before `sbatch` and exits non-zero (`ERROR: v2 requires clean, committed toolkit and harness source`) if either copy is dirty or not a clean git checkout:

```bash
PYTHONPATH="$WORK/src/toolkit" python3 -B -c "import pathlib, sys; from campaign_toolkit import descriptor, record_run; d = descriptor.set_root(sys.argv[1]); tk = record_run.toolkit_identity(pathlib.Path(record_run.__file__).resolve().parent.parent); hs = {'commit': record_run.git(d.root, 'rev-parse', 'HEAD'), **record_run.harness_source_state(d)}; sys.exit('ERROR: v2 requires clean, committed toolkit and harness source') if (tk['dirty'] or hs['dirty']) else print(f\"SOURCE_CHECK_OK toolkit={tk['commit']} dirty={tk['dirty']} harness={hs['commit']} dirty={hs['dirty']}\")" "$WORK/src/harness"
```

Verified output before submission:

```text
SOURCE_CHECK_OK toolkit=6ec21845029aa16175571ac07501bbb1abbbc5e3 dirty=False harness=bcc3c8086d659fb5485741ed7e9e37ce4ba03b2e dirty=False
```

## Superseded Record: Job `19164` (`76e01a0511c1981bdcc50a1e324e3d869b0b06aa`)

> **SUPERSEDED — NOT the p467.1 table.** Job `19164` (`A-p467-1-colmat532`, `-n 1 -c 60 -t 45 --nice=14500`)
> measured the earlier PR `#532` head `76e01a0511c1981bdcc50a1e324e3d869b0b06aa`, which was replaced by
> `4f3bd8da57a2558d0593d9066ec1eba14343ad4e`.

- Slurm state: `COMPLETED`, ExitCode `0:0`, Start `2027-01-03T02:42:05`, End `2027-01-03T03:11:39`, Elapsed `00:29:34`, Node `keyaki`
- Superseded branch binary: `fbench-branch` sha256 `c5e66486a468199b87fda63e2835fd50e0867e395daa55e0b219506bb691851c`, `Cargo.lock` sha256 `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`, build time `400s` (`BUILD_VENDOR=openblas`, `BUILD_TARGET_CPU=default`, `BUILD_TARGET_FEATURES=default`, `BUILD_FORK_API=parshape`, `BUILD_TEAM_API=threadteam`, `BUILD_SYLVESTER_API=present`)
- Fetched from `keyaki` via `fetch.sh` and preserved locally under `harvested-19164-superseded-76e01a05/` (metadata archived in `superseded-19164-76e01a05/`).

## Completed Job `19169` (`4f3bd8da57a2558d0593d9066ec1eba14343ad4e`)

- Slurm job ID: `19169` (`A-p467-1-colmat532`, `-p cpu -w keyaki -n 1 -c 60 -t 45 --nice=14500`, class A)
- Slurm state: `COMPLETED`, ExitCode `0:0`, Start `2027-01-03T04:04:30+09:00`, End `2027-01-03T04:34:04+09:00`, Elapsed `00:29:34`, Node `keyaki`
- Built `fbench-branch` (`4f3bd8da57a2558d0593d9066ec1eba14343ad4e`):
  - `bin_sha256`: `f090597301f9667dc3d64432784e40614ec8cabb921e06af07cfa02dc3e0047a`
  - `Cargo.lock` sha256 (`BUILD_LOCK_SHA256`): `37fd3f16ee091f84ea1258029eb4adb02ecbd0cfbf463390873ea576615119da`
  - Build time: `402s` (`BUILD_VENDOR=openblas`, `BUILD_TARGET_CPU=default`, `BUILD_TARGET_FEATURES=default`, `BUILD_FORK_API=parshape`, `BUILD_TEAM_API=threadteam`, `BUILD_SYLVESTER_API=present`, `FAER_FORK_DIRTY=false`, `FAER_UPSTREAM_DIRTY=false`)
- Correctness verification: `fbench-branch verify` passed (`all comparisons within tolerance`) at `4T` (`4096x256`, `f64`/`c64`, `block`/`sequence`) and `60T` smoke (`4096x96`, `f64`, `block`/`sequence`).
- Host / idle guards: all pre/post `power_check` OK (`governor=performance`, `boost=0`, `thp=madvise`, `mhz_median=2000.0` across all 36 cells); all pre/post `idle_check` OK (`worst_busy_pct=0.00%`, limit `5.00%`).
- Harvested files in this directory: `binaries_sha256.tsv`, `binaries.sha256`, `fbench-info-branch-t60.txt`, `rows_all.tsv` (972 rows), `summary.tsv` (36 cells), `summary.md`.

### Merge Gate Check

Gate definition: (1) no cell > 3% slower than column-only baseline `6a3d1a0b` (`Br/Base <= 1.03`), and (2) `16384x256` keeps its win.

- **`16384x256` keeps its win (12/12 cells PASS)**: `Br/Base` ranges from `0.2967` to `0.6388` (and beats `main` on all 12/12 cells, `Br/Main = 0.4973–0.9720`).
- **No cell > 3% slower than baseline (`Br/Base <= 1.03`)**:
  - **34 / 36 cells** are `<= 1.0233` (including all 18/18 `f64` cells, all `4096x256` cells at `0.6255–1.0192`, and all `T=16`/`T=32` cells).
  - **2 / 36 cells exceed `1.03`** (both at `c64` `4096x96` `T=60`, where both `baseline` and `branch` show wide round-to-round spread while `main` is `1.395–1.433x` slower than baseline):
    - `c64 block(basis=96,target=96) 4096x96 T=60`: `Base = 2.3025 ms` (rounds `2.2526 / 2.3025 / 2.6369`), `Main = 3.3001 ms` (`Main/Base = 1.4332`), `Branch = 2.5486 ms` (rounds `2.2429 / 2.9750 / 2.5486`), **`Br/Base = 1.1069`** (`+10.69%`), `Br/Main = 0.7723`, `Faer Br/Base = 1.0233`.
    - `c64 sequence(basis=96,target=96) 4096x96 T=60`: `Base = 2.4036 ms` (rounds `2.2974 / 2.4036 / 2.8753`), `Main = 3.3535 ms` (`Main/Base = 1.3952`), `Branch = 2.6153 ms` (rounds `2.9416 / 2.5314 / 2.6153`), **`Br/Base = 1.0881`** (`+8.81%`), `Br/Main = 0.7799`, `Faer Br/Base = 1.0190`.
- **Upstream `faer` control (`Faer Br/Base`)**: range `0.8832–1.1292` across 36 cells (30/36 within `±3%`; outliers at `f64 block 4096x96 T=16` `1.0813`, `T=32` `1.1292`, `f64 block 4096x256 T=16` `1.0558`, `f64 seq 4096x96 T=32` `1.0503`, `f64 seq 4096x256 T=16` `0.9663`, `c64 block 16384x256 T=16` `0.8832`).

### Three-Arm Scaling Table (Job `19169`, `order=f`, medians of 3 rounds × 5 reps)

#### `f64` — `block` (`order=f`)

| Shape | T | Base (ms) | Main (ms) | Branch (ms) | Br/Base | Br/Main | Main/Base | Faer Br/Base | OpenBLAS (ms) | Br/OB | MHz |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096x96 | 16 | 1.3109 | 0.9049 | 0.7289 | 0.5560 | 0.8055 | 0.6903 | 1.0813 | 1.5252 | 0.4779 | 2000.0 |
| 4096x96 | 32 | 1.0135 | 1.0671 | 1.0207 | 1.0071 | 0.9565 | 1.0529 | 1.1292 | 1.3532 | 0.7543 | 2000.0 |
| 4096x96 | 60 | 1.0389 | 1.4698 | 1.0631 | 1.0233 | 0.7233 | 1.4148 | 1.0262 | 1.5753 | 0.6748 | 2000.0 |
| 4096x256 | 16 | 6.2871 | 5.0402 | 3.9435 | 0.6272 | 0.7824 | 0.8017 | 1.0558 | 7.5157 | 0.5247 | 2000.0 |
| 4096x256 | 32 | 4.5849 | 5.5274 | 4.6028 | 1.0039 | 0.8327 | 1.2056 | 0.9999 | 7.0491 | 0.6530 | 2000.0 |
| 4096x256 | 60 | 4.5877 | 7.9186 | 4.5649 | 0.9950 | 0.5765 | 1.7261 | 0.9950 | 6.0751 | 0.7514 | 2000.0 |
| 16384x256 | 16 | 26.0924 | 12.8533 | 12.2286 | 0.4687 | 0.9514 | 0.4926 | 0.9710 | 17.6536 | 0.6927 | 2000.0 |
| 16384x256 | 32 | 18.4020 | 9.5670 | 7.0580 | 0.3835 | 0.7377 | 0.5199 | 0.9994 | 16.6431 | 0.4241 | 2000.0 |
| 16384x256 | 60 | 19.6863 | 11.9640 | 5.9500 | 0.3022 | 0.4973 | 0.6077 | 1.0034 | 12.4536 | 0.4778 | 2000.0 |

#### `f64` — `sequence` (`order=f`)

| Shape | T | Base (ms) | Main (ms) | Branch (ms) | Br/Base | Br/Main | Main/Base | Faer Br/Base | OpenBLAS (ms) | Br/OB | MHz |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096x96 | 16 | 1.3011 | 0.8993 | 0.7258 | 0.5578 | 0.8070 | 0.6912 | 0.9959 | 4.6660 | 0.1555 | 2000.0 |
| 4096x96 | 32 | 1.0326 | 1.0651 | 1.0559 | 1.0226 | 0.9914 | 1.0315 | 1.0503 | 4.8297 | 0.2186 | 2000.0 |
| 4096x96 | 60 | 1.0730 | 1.3119 | 1.0885 | 1.0144 | 0.8297 | 1.2226 | 1.0125 | 4.9870 | 0.2183 | 2000.0 |
| 4096x256 | 16 | 6.2878 | 5.0327 | 3.9331 | 0.6255 | 0.7815 | 0.8004 | 0.9663 | 18.7328 | 0.2100 | 2000.0 |
| 4096x256 | 32 | 4.4734 | 5.6271 | 4.5593 | 1.0192 | 0.8102 | 1.2579 | 1.0060 | 16.2196 | 0.2811 | 2000.0 |
| 4096x256 | 60 | 4.6277 | 8.8614 | 4.6001 | 0.9940 | 0.5191 | 1.9148 | 0.9952 | 18.9383 | 0.2429 | 2000.0 |
| 16384x256 | 16 | 26.0308 | 12.9191 | 12.1738 | 0.4677 | 0.9423 | 0.4963 | 1.0091 | 58.5366 | 0.2080 | 2000.0 |
| 16384x256 | 32 | 18.5313 | 9.5510 | 7.2575 | 0.3916 | 0.7599 | 0.5154 | 0.9983 | 51.1930 | 0.1418 | 2000.0 |
| 16384x256 | 60 | 19.5273 | 12.3408 | 6.3986 | 0.3277 | 0.5185 | 0.6320 | 1.0074 | 59.6037 | 0.1074 | 2000.0 |

#### `c64` — `block` (`order=f`)

| Shape | T | Base (ms) | Main (ms) | Branch (ms) | Br/Base | Br/Main | Main/Base | Faer Br/Base | OpenBLAS (ms) | Br/OB | MHz |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096x96 | 16 | 3.1165 | 2.6665 | 2.2092 | 0.7089 | 0.8285 | 0.8556 | 0.9921 | 2.8995 | 0.7619 | 2000.0 |
| 4096x96 | 32 | 2.1852 | 2.2731 | 2.2214 | 1.0166 | 0.9772 | 1.0403 | 1.0090 | 2.3714 | 0.9367 | 2000.0 |
| 4096x96 | 60 | 2.3025 | 3.3001 | 2.5486 | **1.1069** | 0.7723 | 1.4332 | 1.0233 | 2.7388 | 0.9305 | 2000.0 |
| 4096x256 | 16 | 17.3679 | 13.5140 | 11.5433 | 0.6646 | 0.8542 | 0.7781 | 1.0087 | 15.2798 | 0.7555 | 2000.0 |
| 4096x256 | 32 | 12.0618 | 12.5853 | 11.9367 | 0.9896 | 0.9485 | 1.0434 | 0.9977 | 11.4518 | 1.0423 | 2000.0 |
| 4096x256 | 60 | 13.2628 | 18.4354 | 13.1188 | 0.9891 | 0.7116 | 1.3900 | 0.9985 | 9.2664 | 1.4157 | 2000.0 |
| 16384x256 | 16 | 67.0639 | 44.0697 | 42.8371 | 0.6388 | 0.9720 | 0.6571 | 0.8832 | 45.7906 | 0.9355 | 2000.0 |
| 16384x256 | 32 | 43.0897 | 26.0516 | 23.2170 | 0.5388 | 0.8912 | 0.6046 | 1.0004 | 32.6942 | 0.7101 | 2000.0 |
| 16384x256 | 60 | 46.5366 | 24.1746 | 14.8628 | 0.3194 | 0.6148 | 0.5195 | 1.0068 | 24.8783 | 0.5974 | 2000.0 |

#### `c64` — `sequence` (`order=f`)

| Shape | T | Base (ms) | Main (ms) | Branch (ms) | Br/Base | Br/Main | Main/Base | Faer Br/Base | OpenBLAS (ms) | Br/OB | MHz |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 4096x96 | 16 | 3.0892 | 2.6668 | 2.2072 | 0.7145 | 0.8276 | 0.8633 | 1.0164 | 8.7943 | 0.2510 | 2000.0 |
| 4096x96 | 32 | 2.2256 | 2.3265 | 2.2211 | 0.9980 | 0.9547 | 1.0453 | 1.0152 | 8.5909 | 0.2585 | 2000.0 |
| 4096x96 | 60 | 2.4036 | 3.3535 | 2.6153 | **1.0881** | 0.7799 | 1.3952 | 1.0190 | 8.9289 | 0.2929 | 2000.0 |
| 4096x256 | 16 | 17.3286 | 13.5027 | 11.5879 | 0.6687 | 0.8582 | 0.7792 | 1.0131 | 31.2986 | 0.3702 | 2000.0 |
| 4096x256 | 32 | 12.1537 | 12.7291 | 12.3120 | 1.0130 | 0.9672 | 1.0473 | 0.9795 | 25.4585 | 0.4836 | 2000.0 |
| 4096x256 | 60 | 13.2108 | 18.4900 | 13.0766 | 0.9898 | 0.7072 | 1.3996 | 0.9960 | 32.4514 | 0.4030 | 2000.0 |
| 16384x256 | 16 | 67.5855 | 44.2809 | 42.9163 | 0.6350 | 0.9692 | 0.6552 | 0.9991 | 110.5829 | 0.3881 | 2000.0 |
| 16384x256 | 32 | 43.1012 | 26.0146 | 23.0890 | 0.5357 | 0.8875 | 0.6036 | 0.9852 | 101.7666 | 0.2269 | 2000.0 |
| 16384x256 | 60 | 47.7293 | 24.1384 | 14.1592 | 0.2967 | 0.5866 | 0.5057 | 1.0073 | 117.3875 | 0.1206 | 2000.0 |

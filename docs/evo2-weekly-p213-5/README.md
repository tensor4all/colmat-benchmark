# evo2 weekly rerun (step p213.5, #337)

Production now submits one exclusive Slurm job per (suite, vendor, regime, thread count), under `~/work/colmat-evo2/`. Each job needs a matching dry-run receipt before submission. The selected large suite needs 9 production jobs per arm instead of 3; the full small suite needs 32 per arm instead of 4. No new timing or live submissions were made for this correction.

## Job 1015: archived leftovers (not a complete run)

The archived Slurm log `~/work/archive/colmat-evo2-weekly-20261221/logs/colmat-p177.2-large-aocl-1015.out` confirms job `1015` timed out on `EVO-X2`. `build-info.json` identifies the library revision below and upstream `0539947ffb757a739d7e703a7d2fa0c792a909c1`. The harness revision and `nproc` are unverified (binary info reports 16 logical CPUs, not a recorded `nproc`).

Paths below are relative to `~/work/archive/colmat-evo2-weekly-20261221/checkouts/large-aocl/data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261221T171641Z-evo2-large-aocl-j1015/`. From that directory, run `sha256sum run0-{gemm-large,linalg-large}-{4,8,16}t.csv` to check the timing CSV identities. Measured MHz is the min–max of the `freq_khz` column in each adjacent `<CSV stem>.freq.csv`, divided by 1000; it is not a host snapshot. Model time extrapolates each surviving `run0` CSV to three repeats; it is not elapsed walltime.

| Library revision | Host | Measured MHz | nproc | Slurm job | CSV path | SHA-256 | OK rows | Modeled timing | Job limit estimate |
| --- | --- | --- | --- | --- | --- | --- | ---: | --- | --- |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–3002.133 | unverified | `1015` | `run0-gemm-large-16t.csv` | `d4a58c12ecb97afa8315f24c69e1cd30ac2da37a5770374a283d32462f7120be` | 24 | `00:00:22` | `01:05:00` |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–2988.657 | unverified | `1015` | `run0-gemm-large-4t.csv` | `b2a009e15b6a94a1276a7d7e98f2a5d5d41a77e8093b1b4c5f1bc54eaebf8c26` | 24 | `00:00:31` | `01:05:00` |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–3010.183 | unverified | `1015` | `run0-gemm-large-8t.csv` | `f3bb4700dd4338cb6b7f5b07348923d7309637ace80d8ddcbd9207bfe1fbe7ed` | 24 | `00:00:25` | `01:05:00` |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–3015.827 | unverified | `1015` | `run0-linalg-large-16t.csv` | `a5900cab92f338b2fdb083605e6a7444baead0bd7fd2359a9d07691acd988cd2` | 332 | `00:24:33` | `01:50:00` |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–3005.011 | unverified | `1015` | `run0-linalg-large-4t.csv` | `7c71612100091eebee99157d01e5d3c10a8e78b7dfd879274d68e1537273b5d1` | 332 | `00:26:35` | `01:55:00` |
| `c9ed26208a4e87d12a0484ddf15a4975c38f4d78` | EVO-X2 | 2000.000–3010.134 | unverified | `1015` | `run0-linalg-large-8t.csv` | `02220ff00fe781192226ab1d8fe59601e6a764442e3dd221f07edf7ce83e85e6` | 332 | `00:23:46` | `01:50:00` |

## December 11 baseline: modeled limits, not new measurements

Source: committed [`run.yaml`](../../data/results/evo2-zen5-16c-smt-off/colmat-kernels-large/20261211T163659Z-7b9ad9af-large-aocl/run.yaml) and adjacent timing CSVs. Harness `2e6214eff63b5ba75c714730776dc35ae82a0b99`, upstream `0539947ffb757a739d7e703a7d2fa0c792a909c1`, vendor AOCL. The manifest records `host.hostname` and documents `nproc=16` in the host notes, but no measured MHz or Slurm job ID was verified for this baseline. These estimates do not use job `1015`.

For each planned job, the model uses the `run0` OK rows: three repeats of `250 ms + 5 × total_ms` per row. The limit is `3600 s + 2 × modeled timing`, rounded up to 300 s. Nine planned jobs would produce 27 timing CSVs; the job IDs do not exist for this plan yet.

| Library revision | Host | Measured MHz | nproc | Source job ID | Threads | Regime | OK rows per repeat | Modeled timing (min) | Job limit estimate |
| --- | --- | --- | ---: | --- | ---: | --- | ---: | ---: | --- |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 4 | `linalg-boundary` | 664 | 9.9 | `01:20:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 4 | `linalg-large` | 332 | 26.7 | `01:55:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 4 | `gemm-large` | 24 | 0.5 | `01:05:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 8 | `linalg-boundary` | 664 | 9.9 | `01:20:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 8 | `linalg-large` | 332 | 23.9 | `01:50:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 8 | `gemm-large` | 24 | 0.4 | `01:05:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 16 | `linalg-boundary` | 664 | 10.3 | `01:25:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 16 | `linalg-large` | 332 | 24.5 | `01:50:00` |
| `7b9ad9af145a9ee61eff22def10fdc9453562398` | EVO-X2 | unverified | 16 | unverified | 16 | `gemm-large` | 24 | 0.4 | `01:05:00` |

# EVO-X2 tall-tiny GEMM evidence

Requested pin: `67eb13220d9d11462e252d4d46ccc449803f149f`. The earlier pilot and follow-ups measured different revisions; no rows below count as certified coverage at this pin. The new exclusive pilot is job 4143. Follow-ups must wait for it to qualify.

No certified quiet AArch64 M-series host exists in this project, so the x86-64 evo2 rows are the deliverable.

## Certified grid coverage: 0/32

`Pilot` and `Pending` both mean not measured at the requested pin in this snapshot. Slurm reported `JobState=PENDING Reason=Resources Dependency=(null)` for pilot 4143 (scheduler evaluation 2026-12-26 11:15:53, evo2 local time). Slurm estimated a start at 11:50:42. The pilot had not run, so there is no guard failure line and no pilot rows were available. The other 31 cells await pilot qualification; no follow-up chain was submitted.

| Shape | f32 | f64 | c32 | c64 |
|---|---|---|---|---|
| 256x2x2 | Pending | Pending | Pending | Pending |
| 256x2x3 | Pending | Pending | Pending | Pending |
| 1024x2x2 | Pending | Pending | Pending | Pending |
| 1024x2x3 | Pending | Pending | Pending | Pending |
| 1025x2x2 | Pending | Pilot 4143 | Pending | Pending |
| 1025x2x3 | Pending | Pending | Pending | Pending |
| 4096x2x2 | Pending | Pending | Pending | Pending |
| 4096x2x3 | Pending | Pending | Pending | Pending |

## Archived diagnostic process rows

The timing and observed mean MHz come from the accepted process CSVs. `nproc` is from the affinity-pinned observer (the allocation has 16 logical CPUs). The columns use the recorder’s shape order.

| Job | Arm | Process | Shape | Dtype | Host | nproc | Mean MHz | ms |
|---|---|---|---|---|---|---|---|---|
| 3708 | before | run0 | 1025x2x2 | f64 | EVO-X2 | 8 | 2965.281 | 0.000500 |
| 3708 | before | run1 | 1025x2x2 | f64 | EVO-X2 | 8 | 2966.317 | 0.000510 |
| 3708 | before | run2 | 1025x2x2 | f64 | EVO-X2 | 8 | 2966.244 | 0.000480 |
| 3708 | after | run0 | 1025x2x2 | f64 | EVO-X2 | 8 | 2976.635 | 0.000330 |
| 3708 | after | run1 | 1025x2x2 | f64 | EVO-X2 | 8 | 2974.867 | 0.000310 |
| 3708 | after | run2 | 1025x2x2 | f64 | EVO-X2 | 8 | 2970.499 | 0.000310 |
| 3723 | before | run0 | 683x2x3 | f64 | EVO-X2 | 8 | 2973.477 | 0.000390 |
| 3723 | before | run1 | 683x2x3 | f64 | EVO-X2 | 8 | 2972.021 | 0.000400 |
| 3723 | before | run2 | 683x2x3 | f64 | EVO-X2 | 8 | 2965.273 | 0.000400 |
| 3723 | after | run0 | 683x2x3 | f64 | EVO-X2 | 8 | 2975.824 | 0.000250 |
| 3723 | after | run1 | 683x2x3 | f64 | EVO-X2 | 8 | 2975.990 | 0.000280 |
| 3723 | after | run2 | 683x2x3 | f64 | EVO-X2 | 8 | 2976.351 | 0.000270 |
| 3724 | before | run0 | 513x2x4 | f64 | EVO-X2 | 8 | 2971.941 | 0.000370 |
| 3724 | before | run1 | 513x2x4 | f64 | EVO-X2 | 8 | 2971.908 | 0.000360 |
| 3724 | before | run2 | 513x2x4 | f64 | EVO-X2 | 8 | 2971.548 | 0.000380 |
| 3724 | after | run0 | 513x2x4 | f64 | EVO-X2 | 8 | 2975.310 | 0.000370 |
| 3724 | after | run1 | 513x2x4 | f64 | EVO-X2 | 8 | 2976.059 | 0.000280 |
| 3724 | after | run2 | 513x2x4 | f64 | EVO-X2 | 8 | 2973.558 | 0.000270 |
| 3725 | before | run0 | 683x3x2 | f64 | EVO-X2 | 8 | 2972.599 | 0.000400 |
| 3725 | before | run1 | 683x3x2 | f64 | EVO-X2 | 8 | 2975.037 | 0.000470 |
| 3725 | before | run2 | 683x3x2 | f64 | EVO-X2 | 8 | 2972.528 | 0.000420 |
| 3725 | after | run0 | 683x3x2 | f64 | EVO-X2 | 8 | 2975.555 | 0.000270 |
| 3725 | after | run1 | 683x3x2 | f64 | EVO-X2 | 8 | 2974.680 | 0.000270 |
| 3725 | after | run2 | 683x3x2 | f64 | EVO-X2 | 8 | 2974.126 | 0.000270 |
| 3726 | before | run0 | 456x3x3 | f64 | EVO-X2 | 8 | 2972.062 | 0.000360 |
| 3726 | before | run1 | 456x3x3 | f64 | EVO-X2 | 8 | 2970.061 | 0.000360 |
| 3726 | before | run2 | 456x3x3 | f64 | EVO-X2 | 8 | 2971.114 | 0.000350 |
| 3726 | after | run0 | 456x3x3 | f64 | EVO-X2 | 8 | 2976.236 | 0.000240 |
| 3726 | after | run1 | 456x3x3 | f64 | EVO-X2 | 8 | 2975.921 | 0.000250 |
| 3726 | after | run2 | 456x3x3 | f64 | EVO-X2 | 8 | 2975.715 | 0.000260 |
| 3727 | before | run0 | 342x3x4 | f64 | EVO-X2 | 8 | 2971.700 | 0.000300 |
| 3727 | before | run1 | 342x3x4 | f64 | EVO-X2 | 8 | 2971.257 | 0.000330 |
| 3727 | before | run2 | 342x3x4 | f64 | EVO-X2 | 8 | 2972.779 | 0.000320 |
| 3727 | after | run0 | 342x3x4 | f64 | EVO-X2 | 8 | 2975.264 | 0.000260 |
| 3727 | after | run1 | 342x3x4 | f64 | EVO-X2 | 8 | 2977.524 | 0.000260 |
| 3727 | after | run2 | 342x3x4 | f64 | EVO-X2 | 8 | 2975.345 | 0.000280 |
| 3728 | before | run0 | 513x4x2 | f64 | EVO-X2 | 8 | 2972.342 | 0.000380 |
| 3728 | before | run1 | 513x4x2 | f64 | EVO-X2 | 8 | 2971.925 | 0.000400 |
| 3728 | before | run2 | 513x4x2 | f64 | EVO-X2 | 8 | 2972.897 | 0.000370 |
| 3728 | after | run0 | 513x4x2 | f64 | EVO-X2 | 8 | 2977.129 | 0.000290 |
| 3728 | after | run1 | 513x4x2 | f64 | EVO-X2 | 8 | 2973.496 | 0.000280 |
| 3728 | after | run2 | 513x4x2 | f64 | EVO-X2 | 8 | 2975.283 | 0.000270 |
| 3729 | before | run0 | 342x4x3 | f64 | EVO-X2 | 8 | 2971.669 | 0.000330 |
| 3729 | before | run1 | 342x4x3 | f64 | EVO-X2 | 8 | 2973.031 | 0.000310 |
| 3729 | before | run2 | 342x4x3 | f64 | EVO-X2 | 8 | 2972.271 | 0.000330 |
| 3729 | after | run0 | 342x4x3 | f64 | EVO-X2 | 8 | 2977.113 | 0.000260 |
| 3729 | after | run1 | 342x4x3 | f64 | EVO-X2 | 8 | 2973.268 | 0.000260 |
| 3729 | after | run2 | 342x4x3 | f64 | EVO-X2 | 8 | 2976.403 | 0.000260 |
| 3730 | before | run0 | 257x4x4 | f64 | EVO-X2 | 8 | 2973.943 | 0.000310 |
| 3730 | before | run1 | 257x4x4 | f64 | EVO-X2 | 8 | 2970.831 | 0.000310 |
| 3730 | before | run2 | 257x4x4 | f64 | EVO-X2 | 8 | 2973.820 | 0.000290 |
| 3730 | after | run0 | 257x4x4 | f64 | EVO-X2 | 8 | 2976.238 | 0.000300 |
| 3730 | after | run1 | 257x4x4 | f64 | EVO-X2 | 8 | 2976.555 | 0.000280 |
| 3730 | after | run2 | 257x4x4 | f64 | EVO-X2 | 8 | 2976.565 | 0.000250 |

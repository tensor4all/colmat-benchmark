# Ohtaka p175.3 evidence archive (2026-12-23)

This is an evidence archive, not a baseline publication. The 32 supplied files retain their original names, column order and bytes. The boundary slice does not include a complete run manifest; the GEMM records are diagnostic-only. No measurements were rerun.

## CPU-2 large MKL boundary slice

The [original run directory](20261218T211203Z-p31-cpu2-large-mkl-run2/) contains the four timing CSVs and their frequency, affinity and guard sidecars. The Slurm logs map them to the jobs below. The `ohtaka-cpu` profile has 128 logical CPUs; per-job `nproc` was not captured in these logs. The frequency sidecars have no populated `freq_khz` samples. The logs identify the binary path but do not establish the full fork, upstream and harness revisions.

| Job | Host | Threads | Rows OK | Rows FAIL |
|---|---|---:|---:|---:|
| [3275663](logs/p175-b16.3275663.log) | c18u03n2 | 16 | 56 | 0 |
| [3275664](logs/p175-b32.3275664.log) | c18u05n1 | 32 | 56 | 0 |
| [3275665](logs/p175-b64.3275665.log) | c18u04n4 | 64 | 56 | 0 |
| [3275666](logs/p175-b128.3275666.log) | c18u02n4 | 128 | 56 | 0 |

The cpu-1/cpu-2 campaign accounting supplied with the archive is 1.603 node-h. Four cpu-2 cells remain missing from campaign coverage; they are not failed CSV rows. The archive contains only the four cpu-2 boundary cells above, not a separate cpu-1 result.

## GEMM diagnostics

Both jobs record revision `13bb8a37824e28347d40e826bce24b8f451f689d`. Active MHz was not verified; the median `/proc/cpuinfo` snapshot was 4000 MHz on both hosts. Raw trial counts are separate from TSV summary row counts.

| Job | Host | nproc | Raw trials with timings | Summary rows | Node-h |
|---|---|---:|---:|---:|---:|
| [3275667](measurement-3275667/summary.md) | c18fat3 | 112 | 14 | 2 | 0.043 |
| [3270965](measurement-3270965/summary.md) | c18fat7 | 112 | 210 | 30 | 0.164 |

The reported 1.646 node-h subtotal includes jobs 3275663–3275667; adding the earlier 3270965 diagnostic gives 1.810 node-h. No result rows are included for fat-1 job 3257241.

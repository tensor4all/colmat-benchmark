# Ohtaka p175.3 evidence archive (2026-12-23)

This is an evidence archive, not a baseline publication. The 32 supplied files retain their original names, column order and bytes. The boundary slice does not include a complete run manifest; the GEMM records are diagnostic-only. No measurements were rerun.

Branch note: `evo-w4/p175.3-ohtaka-2026-12-23` is based on `c9eb8ea652edd1c4b68615256222ed3522dffaa9`, behind `origin/main` (`2cec567d04104d967d240e94d45d8e0d400898c2`), with no merge conflict.

## CPU-2 large MKL boundary slice

The [original run directory](20261218T211203Z-p31-cpu2-large-mkl-run2/) contains the four timing CSVs and their frequency, affinity and guard sidecars. The Slurm logs map them to the jobs below. The `ohtaka-cpu` profile has 128 logical CPUs; per-job `nproc` was not captured in these logs. The frequency sidecars have no populated `freq_khz` samples. The logs identify the binary path (`7b9ad9af145a-mkl`) but do not establish the full fork, upstream and harness revisions.

Branch-vs-main note: the pinned `colmat-rs` revision `7b9ad9af145a9ee61eff22def10fdc9453562398` (matching the binary path prefix `7b9ad9af145a`) is 92 commits behind `colmat-rs` `main` (does not contain `main`).

| Revision | Job | Host | nproc | MHz | Threads | Rows OK | Rows FAIL | Walltime (s) | Node-h (log) |
|---|---|---|---:|---|---:|---:|---:|---:|---:|
| `unverified (binary path 7b9ad9af145a-mkl)` | [3275663](logs/p175-b16.3275663.log) | c18u03n2 | unverified | unverified | 16 | 56 | 0 | 1493 | 0.415 |
| `unverified (binary path 7b9ad9af145a-mkl)` | [3275664](logs/p175-b32.3275664.log) | c18u05n1 | unverified | unverified | 32 | 56 | 0 | 1049 | 0.291 |
| `unverified (binary path 7b9ad9af145a-mkl)` | [3275665](logs/p175-b64.3275665.log) | c18u04n4 | unverified | unverified | 64 | 56 | 0 | 1149 | 0.319 |
| `unverified (binary path 7b9ad9af145a-mkl)` | [3275666](logs/p175-b128.3275666.log) | c18u02n4 | unverified | unverified | 128 | 56 | 0 | 2075 | 0.576 |

Node-hour accounting uses `walltime × node-count / 3600` (1 node per job): the four CPU-2 jobs `3275663–3275666` alone sum to `(1493 + 1049 + 1149 + 2075) s × 1 node / 3600 = 5766 / 3600 = 1.602 node-h` from script timestamps, corresponding to `1.603 node-h` in Slurm `sacct` accounting (the four CPU-2 jobs alone, not a combined `cpu-1`/`cpu-2` total). Job `3257240`: Slurm `TIMEOUT`, elapsed `24:00:19`, 1 node. Jobs `3275663–3275666` completed all four cells by 2026-12-23 15:19 +09:00 (Slurm `COMPLETED`, 56/56 rows each); no cells remain missing and no rerun is needed. The archive contains only the four CPU-2 boundary cells above, not a separate `cpu-1` result.

## GEMM diagnostics

Both jobs record revision `13bb8a37824e28347d40e826bce24b8f451f689d` (identical to `tensor4all/t4a-private-gemm-x86` `main`; contains `main`). Active MHz was not verified; the median `/proc/cpuinfo` snapshot was 4000 MHz on both hosts. Raw trial counts are separate from TSV summary row counts.

| Revision | Job | Host | nproc | MHz | Raw trials with timings | Summary rows | Walltime (s) | Node-h |
|---|---|---|---:|---|---:|---:|---:|---:|
| `13bb8a37824e28347d40e826bce24b8f451f689d` | [3275667](measurement-3275667/summary.md) | c18fat3 | 112 | unverified | 14 | 2 | 154 | 0.043 |
| `13bb8a37824e28347d40e826bce24b8f451f689d` | [3270965](measurement-3270965/summary.md) | c18fat7 | 112 | unverified | 210 | 30 | Slurm elapsed: 00:09:50 (590 s) | 0.1639 |

Using `walltime × node-count / 3600` (1 node per job): GEMM job `3275667` took `154 s × 1 / 3600 = 0.043 node-h` from [logs/gemm37-r1536.3275667.out](logs/gemm37-r1536.3275667.out), giving a subtotal of `1.603 + 0.043 = 1.646 node-h` for jobs `3275663–3275667` (`5920 s / 3600 = 1.644 node-h` from script timestamps). Per the Slurm accounting record supplied for GEMM job `3270965`: `COMPLETED`, 2026-12-21 18:30:41–18:40:31, Elapsed `00:09:50` (590 s), 1 node, `590 × 1 / 3600 = 0.1639 node-h`. The completed p175.3 jobs used `1.603 + 0.043 + 0.164 = 1.810 node-h` of the approved `2.1 node-h`. The manifest-derived `265.86 s` ([manifest.json](measurement-3270965/manifest.json)) covers only the measurement loop, not Slurm elapsed time.

Fat-1 job `3257241` had 0 rows because the harness failed (it is a failed run, not a measurement, and contributes no result rows).

## Archived artifact checksums (SHA-256)

```text
db450beab6beec30e99641985324dd979a6bdaa31373618c05d2150830d0f11f  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-128t.csv
0055bbde8d6695eadddbc6d28d8aeefb1e37938464766cd8e12d644bdf966ef3  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-128t.csv.affinity
e5976176bb3e5720e578b533f309df1bc1d7cd9bc7cf88bb2cef5e04aaef4209  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-128t.freq.csv
b3565d6997c4ba27651b6adf98cc05dbaf6d266d896e73315d713d178c300077  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-128t.guard
ea49d8afbfd41f1e1eab06733b79abee7cf068984e891ba8acc5ead3767040b0  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-16t.csv
aa05f46b1395968e5069ce176f6407e5e4cf51ae5c5ce5e04f5d922b98d285f5  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-16t.csv.affinity
cc328c1f0df3f8a780645f303f99a463cee59ad9f2745d325e46ec3a119b440e  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-16t.freq.csv
45ae5dc87c749d435f36fe9606f34488e525650f0ba3cbea78b656c580bb977b  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-16t.guard
d782e947de71c9f61a87989c97d891e741aed821b1a506030b7a870e997e3746  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-32t.csv
81ae7724349343da1c973ab6d49c440e606aa59bd07bbd9c5182527456cd3a58  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-32t.csv.affinity
4ab3a3316cf279a304c91ce620698aa887d7d7aa812bbaf0a078782c0f4da737  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-32t.freq.csv
9f4280f2ea8edc2c05f8ea91f16179e8b82b757f99f73b06d245e1fa587b0f54  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-32t.guard
3d89328f1745b3ee015cce56848673826f5f6c41f2c5be1fdf59f17ea125199c  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-64t.csv
22dd39548bc676821af0239981c4551cd20b3ae791bba791b319cbb3747169f1  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-64t.csv.affinity
420149f5a018bb14e3befb188b076d64bab46eb8117c13adb00a3ec5ee160192  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-64t.freq.csv
4337b04b7ab847a8f275d5c8a969ae47c9f77abfdea8f5badf3d1f3cee34f0c5  20261218T211203Z-p31-cpu2-large-mkl-run2/run1-linalg-ohtaka-boundary-64t.guard
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  logs/gemm37-r1536.3275667.err
3daa94b9da044346185cd0b7311ea835c80b0f212b822158a194f40fd43f21c3  logs/gemm37-r1536.3275667.out
7a1edb83682c1ff4ef45d6b97eb4f38fdad3f77395bec3bd624d364da5f3dd88  logs/p175-b128.3275666.log
2f7619f95319f116f9805159f6deab09a9f56b788710453d38d93f53eb7afd44  logs/p175-b16.3275663.log
65314111f6626ac6b1300bb4807b12f4775a3df5895177994727892d8636111b  logs/p175-b32.3275664.log
9040905ab2f6919de75004c1b07cd2c54fff82f2447e0d13afd4034f82561588  logs/p175-b64.3275665.log
6c1c3d28d43a33419c77d3e29a949b293e94ee403b1a7236180a9496d5eeff94  measurement-3270965/facts.json
067b17aa134752701811ee610f13f9e315881608ee6ffd195796d8a4890db224  measurement-3270965/manifest.json
bb76a068553f194a2d2895d98103d72f6d4de1b22d0d191e5ae697eea7561d47  measurement-3270965/records.jsonl
26aca1c9cacbd7cd70e5a6d6532af726a962290953df21215b7394a1918eb7d7  measurement-3270965/summary.md
d901689e09b234b28c784420bf4aaf0df54d39f2f225550a27a5363b0b444901  measurement-3270965/summary.tsv
a010e6a09dfcacfe3d2e48379a9f053f97950dea514ac1accd83611ff540f4ff  measurement-3275667/facts.json
edf6279fdbac53d8c3583db076bae6371496538dfea84cd81ae157eb2155e790  measurement-3275667/manifest.json
d6fc35d73fba8e838a641c02e0651ad4f6163ba5623c7f9ac1399f86d42f9b20  measurement-3275667/records.jsonl
b016d9242e4f496e234ae7ee85961c7cd8e2210178f3f344ea6680cd2c790ba0  measurement-3275667/summary.md
4af2201788b0637b39bf18d36458e66957d9b5a05351eddfb44d3c40df138d6a  measurement-3275667/summary.tsv
```

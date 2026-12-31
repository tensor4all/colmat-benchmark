# p406.3: householder_apply-f64-f-1024x64-16t ABBA repeat table

- Cell: `householder_apply-f64-f-1024x64-16t` (householder_apply, f64, F order, 1024x64, 16 threads, colmat block variant)
- Before: `460d103b6dafff60850a99233decaecf7a1550cf`; After: `335fb5f76621695821f6636966025356c9e9d679`
- Host EVO-X2, nproc 16 (SMT off, boost off, governor performance, 3.0 GHz cap); job 10454; 6 ABBA rounds (12 runs), 3 AA samples per run, 18 samples per arm

## Paired ABBA rounds (colmat, block variant)

| Round | Order | Before median (ns) | After median (ns) | After/Before | faer before/after (ns) | faer ratio | OpenBLAS before/after (ns) | OpenBLAS ratio | MHz before/after |
|---:|:---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | before,after | 66418.0 | 73648.0 | 1.1089 | 110597.0 / 107727.0 | 0.9740 | 183034.0 / 183545.0 | 1.0028 | 2970.649 / 2967.050 |
| 2 | after,before | 66888.0 | 72228.0 | 1.0798 | 110847.0 / 110796.0 | 0.9995 | 183054.0 / 183123.0 | 1.0004 | 2969.012 / 2969.880 |
| 3 | before,after | 67318.0 | 73998.0 | 1.0992 | 111997.0 / 110177.0 | 0.9837 | 183404.0 / 183985.0 | 1.0032 | 2966.431 / 2967.404 |
| 4 | after,before | 66138.0 | 74148.0 | 1.1211 | 116017.0 / 107387.0 | 0.9256 | 183125.0 / 185044.0 | 1.0105 | 2969.347 / 2968.691 |
| 5 | before,after | 66458.0 | 74858.0 | 1.1264 | 111126.0 / 107977.0 | 0.9717 | 183604.0 / 182444.0 | 0.9937 | 2970.294 / 2966.416 |
| 6 | after,before | 67678.0 | 73398.0 | 1.0845 | 109477.0 / 109096.0 | 0.9965 | 183533.0 / 184004.0 | 1.0026 | 2969.523 / 2969.206 |

## All 12 runs

| Run | Arm | Round | Cell | Median (ns) | Min (ns) | Max (ns) | AA samples | MHz median |
|---|---|---:|---|---:|---:|---:|---:|---:|
| 20261231T121246Z-p406.3-518-after-f-16t-r1-j10454 | after | 1 | householder_apply-f64-f-1024x64-16t | 73648.0 | 71728.0 | 74368.0 | 3 | 2967.050 |
| 20261231T121023Z-p406.3-518-before-f-16t-r1-j10454 | before | 1 | householder_apply-f64-f-1024x64-16t | 66418.0 | 66248.0 | 68118.0 | 3 | 2970.649 |
| 20261231T121535Z-p406.3-518-after-f-16t-r2-j10454 | after | 2 | householder_apply-f64-f-1024x64-16t | 72228.0 | 70978.0 | 74148.0 | 3 | 2969.880 |
| 20261231T121638Z-p406.3-518-before-f-16t-r2-j10454 | before | 2 | householder_apply-f64-f-1024x64-16t | 66888.0 | 65298.0 | 67548.0 | 3 | 2969.012 |
| 20261231T122055Z-p406.3-518-after-f-16t-r3-j10454 | after | 3 | householder_apply-f64-f-1024x64-16t | 73998.0 | 73317.0 | 74508.0 | 3 | 2967.404 |
| 20261231T121919Z-p406.3-518-before-f-16t-r3-j10454 | before | 3 | householder_apply-f64-f-1024x64-16t | 67318.0 | 67028.0 | 70148.0 | 3 | 2966.431 |
| 20261231T122158Z-p406.3-518-after-f-16t-r4-j10454 | after | 4 | householder_apply-f64-f-1024x64-16t | 74148.0 | 73797.0 | 77457.0 | 3 | 2968.691 |
| 20261231T122333Z-p406.3-518-before-f-16t-r4-j10454 | before | 4 | householder_apply-f64-f-1024x64-16t | 66138.0 | 65168.0 | 68298.0 | 3 | 2969.347 |
| 20261231T122759Z-p406.3-518-after-f-16t-r5-j10454 | after | 5 | householder_apply-f64-f-1024x64-16t | 74858.0 | 72868.0 | 75807.0 | 3 | 2966.416 |
| 20261231T122509Z-p406.3-518-before-f-16t-r5-j10454 | before | 5 | householder_apply-f64-f-1024x64-16t | 66458.0 | 65638.0 | 68148.0 | 3 | 2970.294 |
| 20261231T122901Z-p406.3-518-after-f-16t-r6-j10454 | after | 6 | householder_apply-f64-f-1024x64-16t | 73398.0 | 72218.0 | 76388.0 | 3 | 2969.206 |
| 20261231T123003Z-p406.3-518-before-f-16t-r6-j10454 | before | 6 | householder_apply-f64-f-1024x64-16t | 67678.0 | 66787.0 | 67798.0 | 3 | 2969.523 |

## Summary

- colmat before/after median: 66958.0 ns -> 73897.5 ns, ratio 1.103640 (+10.4%) over 18+18 AA samples; before range 65168.0-70148.0 ns, after range 70978.0-77457.0 ns
- before round medians (ns): 66418.0, 66888.0, 67318.0, 66138.0, 66458.0, 67678.0
- after round medians (ns): 73648.0, 72228.0, 73998.0, 74148.0, 74858.0, 73398.0
- A/A controls: faer 111116.0 -> 109006.0 ns (ratio 0.9810); OpenBLAS 183294.5 -> 183375.0 ns (ratio 1.0004)
- MHz: colmat before median 2969.435, after 2968.047
- Verdict: the ~10% regression of householder_apply-f64-f-1024x64-16t at 335fb5f7 reported in p371.1 (ratio 1.088) reproduces (ratio 1.104, consistent in all 6 rounds 1.080-1.126), while the A/A controls stay near 1.0 (faer 0.981, OpenBLAS 1.000) and clock is unchanged (~2.97 GHz).

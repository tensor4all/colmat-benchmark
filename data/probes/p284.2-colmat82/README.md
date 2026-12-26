# p284.2: evo2 QR measurements for `tensor4all/colmat-rs#82`

Status: complete — **24 of 24 QR cells COMPLETED** (cell jobs `3905`, `3973`–`3995`; build-verify job `3904`), all 24 cells guard `PASS` (576 of 576 recorded rows `freq_verdict=PASS`; the 72 `lapack-mkl` C-order rows are declared `skipped`). A pinned 4T/8T re-record is in progress under campaign `p67.2-colmat82-427` on `evo2` (step p67.2).

## Pinned revisions

- `colmat-rs` main HEAD: `54ab1f080431b31f670b0c3ee62e0d9bdc46dee3` (read via `gh api repos/tensor4all/colmat-rs/commits/main` at start)
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` base): `cde6f6f044d7393df505073282959873a6764221`

## Hardware profile

- Host: `EVO-X2` (`evo2-zen5-16c-smt-off`, AMD Ryzen AI MAX+ 395, Zen 5, 16 physical / 16 logical CPUs, `nproc=16`, SMT off, governor `performance`, `cpufreq/boost=0`, timing policy v2)
- Campaign directory on `evo2`: `~/work/p284.2-colmat82/`
- Build: MKL `2026.2` (`MKL_THREADING_LIB=/opt/intel/oneapi/compiler/2026.2/lib/libiomp5.so`), `fbench` SHA-256 `3ec846142d3973d830d5c3ae53768a2c363186c2b219428608f246081eba12a8`; full build record in `build-provenance.json`.

## Planned cells (completed)

- Families: `qr_factor`, `qr`
- Shapes: `4096x256` (primary), `1024x64`
- Dtypes: `f64`, `c64`
- Layouts: `f` (column-major), `c` (row-major)
- Threads: `1`, `4`, `8` (held team)
- Vendor arm: MKL (`colmat`, `faer`, `lapack-mkl`) measured in the same session
- Acceptance bar: `colmat/MKL <= 1.00` at 8T on `4096x256 f64 F`, and no regression at 1T/4T against existing recorded rows (`docs/qr-rebaseline-82/summary.tsv` and `result/evo2-zen5-16c-smt-off/`).

## Recorded cells

Each row is one measured cell and family; the numbers are the recorded medians over the 3 AA repeats (`aa_repeat` 1–3) in `cells/<cell_id>.tsv` (per-repeat rows retained there). `lapack-mkl` is `skipped` for C-order cells: LAPACKE has no row-major route that leaves the clock free of allocation and layout conversion. `colmat api-inclusive` is the composite `qr` API clock; the primary `qr` row is the non-api-inclusive row used for the ratio.

| cell_id | job | host | nproc | shape | dtype | layout | threads | vendor | family | colmat (ms) | faer (ms) | lapack-mkl (ms) | colmat/mkl | colmat api-inclusive (ms) | MHz (min/med/max) | active/idle | guard | status | notice |
| --- | ---: | --- | --- | --- | --- | --- | ---: | --- | --- | ---: | ---: | ---: | ---: | ---: | --- | --- | --- | --- | --- |
| `qr-4096x256-c64-c-1t` | `3981` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 1 | `mkl` | `qr` | `102.998389` | `159.944057` | `skipped` | `—` | `93.804072` | `2961.180` / `2978.593` / `2989.740` | `1213/4` | PASS | ok | — |
| `qr-4096x256-c64-c-1t` | `3981` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 1 | `mkl` | `qr_factor` | `38.947490` | `99.687060` | `skipped` | `—` | `—` | `2961.180` / `2978.593` / `2989.740` | `1213/4` | PASS | ok | — |
| `qr-4096x256-c64-c-4t` | `3982` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 4 | `mkl` | `qr` | `33.636124` | `95.304925` | `skipped` | `—` | `36.985092` | `2911.861` / `2972.143` / `3001.706` | `2763/169` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-c-4t` | `3982` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 4 | `mkl` | `qr_factor` | `14.805058` | `80.302982` | `skipped` | `—` | `—` | `2911.861` / `2972.143` / `3001.706` | `2763/169` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-c-8t` | `3983` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 8 | `mkl` | `qr` | `21.600533` | `91.838437` | `skipped` | `—` | `28.274468` | `2873.861` / `2982.633` / `3009.539` | `4577/391` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-c-8t` | `3983` | `EVO-X2` | 16 | `4096x256` | `c64` | `c` | 8 | `mkl` | `qr_factor` | `10.652336` | `80.872980` | `skipped` | `—` | `—` | `2873.861` / `2982.633` / `3009.539` | `4577/391` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-f-1t` | `3978` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 1 | `mkl` | `qr` | `87.233760` | `84.785736` | `191.816496` | `0.4548` | `93.487138` | `2968.408` / `2980.368` / `2992.037` | `1530/4` | PASS | ok | — |
| `qr-4096x256-c64-f-1t` | `3978` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 1 | `mkl` | `qr_factor` | `33.443199` | `35.127463` | `66.012224` | `0.5066` | `—` | `2968.408` / `2980.368` / `2992.037` | `1530/4` | PASS | ok | — |
| `qr-4096x256-c64-f-4t` | `3979` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 4 | `mkl` | `qr` | `27.050387` | `32.839268` | `50.832044` | `0.5322` | `34.378441` | `2934.242` / `2969.479` / `3001.182` | `3177/179` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-f-4t` | `3979` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 4 | `mkl` | `qr_factor` | `12.701819` | `18.861468` | `19.542308` | `0.6500` | `—` | `2934.242` / `2969.479` / `3001.182` | `3177/179` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-f-8t` | `3980` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 8 | `mkl` | `qr` | `17.510924` | `31.246278` | `28.139154` | `0.6223` | `26.233662` | `2911.385` / `2978.046` / `3013.625` | `4955/405` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-c64-f-8t` | `3980` | `EVO-X2` | 16 | `4096x256` | `c64` | `f` | 8 | `mkl` | `qr_factor` | `9.433880` | `19.061994` | `12.663518` | `0.7450` | `—` | `2911.385` / `2978.046` / `3013.625` | `4955/405` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-c-1t` | `3975` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 1 | `mkl` | `qr` | `27.799203` | `61.551412` | `skipped` | `—` | `28.067175` | `2964.611` / `2980.271` / `2991.766` | `536/3` | PASS | ok | — |
| `qr-4096x256-f64-c-1t` | `3975` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 1 | `mkl` | `qr_factor` | `12.442837` | `47.033362` | `skipped` | `—` | `—` | `2964.611` / `2980.271` / `2991.766` | `536/3` | PASS | ok | — |
| `qr-4096x256-f64-c-4t` | `3976` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 4 | `mkl` | `qr` | `10.627032` | `51.887402` | `skipped` | `—` | `13.313239` | `2913.156` / `2975.341` / `3003.166` | `1632/20` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-c-4t` | `3976` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 4 | `mkl` | `qr_factor` | `5.529299` | `48.308092` | `skipped` | `—` | `—` | `2913.156` / `2975.341` / `3003.166` | `1632/20` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-c-8t` | `3977` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 8 | `mkl` | `qr` | `8.053329` | `50.702516` | `skipped` | `—` | `11.040686` | `2913.082` / `2980.955` / `3014.746` | `3124/28` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-c-8t` | `3977` | `EVO-X2` | 16 | `4096x256` | `f64` | `c` | 8 | `mkl` | `qr_factor` | `4.115192` | `47.078179` | `skipped` | `—` | `—` | `2913.082` / `2980.955` / `3014.746` | `3124/28` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-f-1t` | `3905` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 1 | `mkl` | `qr` | `24.840118` | `24.005205` | `49.111324` | `0.5058` | `26.940271` | `2963.222` / `2978.900` / `2991.019` | `652/4` | PASS | ok | — |
| `qr-4096x256-f64-f-1t` | `3905` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 1 | `mkl` | `qr_factor` | `10.416338` | `11.142964` | `18.509444` | `0.5628` | `—` | `2963.222` / `2978.900` / `2991.019` | `652/4` | PASS | ok | — |
| `qr-4096x256-f64-f-4t` | `3973` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 4 | `mkl` | `qr` | `9.013402` | `12.025247` | `15.666914` | `0.5753` | `11.959600` | `2925.809` / `2971.239` / `3000.441` | `1804/24` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-f-4t` | `3973` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 4 | `mkl` | `qr_factor` | `4.838390` | `8.219696` | `6.759910` | `0.7157` | `—` | `2925.809` / `2971.239` / `3000.441` | `1804/24` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-f-8t` | `3974` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 8 | `mkl` | `qr` | `6.392780` | `13.313929` | `10.189995` | `0.6274` | `9.681900` | `2867.614` / `2978.021` / `3008.201` | `3411/37` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-4096x256-f64-f-8t` | `3974` | `EVO-X2` | 16 | `4096x256` | `f64` | `f` | 8 | `mkl` | `qr_factor` | `3.985956` | `9.245693` | `3.785123` | `1.0531` | `—` | `2867.614` / `2978.021` / `3008.201` | `3411/37` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-c-1t` | `3993` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 1 | `mkl` | `qr` | `1.960549` | `3.069004` | `skipped` | `—` | `2.246920` | `2967.881` / `2973.905` / `2984.603` | `259/3` | PASS | ok | — |
| `qr-1024x64-c64-c-1t` | `3993` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 1 | `mkl` | `qr_factor` | `1.098416` | `2.114654` | `skipped` | `—` | `—` | `2967.881` / `2973.905` / `2984.603` | `259/3` | PASS | ok | — |
| `qr-1024x64-c64-c-4t` | `3994` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 4 | `mkl` | `qr` | `0.921562` | `2.677066` | `skipped` | `—` | `1.352318` | `2942.085` / `2966.364` / `2990.986` | `975/13` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-c-4t` | `3994` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 4 | `mkl` | `qr_factor` | `0.672299` | `2.410035` | `skipped` | `—` | `—` | `2942.085` / `2966.364` / `2990.986` | `975/13` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-c-8t` | `3995` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 8 | `mkl` | `qr` | `0.773646` | `2.608899` | `skipped` | `—` | `1.192133` | `2920.003` / `2967.134` / `3003.553` | `1935/33` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-c-8t` | `3995` | `EVO-X2` | 16 | `1024x64` | `c64` | `c` | 8 | `mkl` | `qr_factor` | `0.588802` | `2.364697` | `skipped` | `—` | `—` | `2920.003` / `2967.134` / `3003.553` | `1935/33` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-f-1t` | `3990` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 1 | `mkl` | `qr` | `1.799703` | `1.940370` | `3.742843` | `0.4808` | `2.170363` | `2968.506` / `2973.162` / `2987.473` | `336/4` | PASS | ok | — |
| `qr-1024x64-c64-f-1t` | `3990` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 1 | `mkl` | `qr_factor` | `0.938281` | `1.104226` | `1.479864` | `0.6340` | `—` | `2968.506` / `2973.162` / `2987.473` | `336/4` | PASS | ok | — |
| `qr-1024x64-c64-f-4t` | `3991` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 4 | `mkl` | `qr` | `0.869634` | `1.174133` | `1.460794` | `0.5953` | `1.280180` | `2942.327` / `2965.704` / `2991.285` | `1260/16` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-f-4t` | `3991` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 4 | `mkl` | `qr_factor` | `0.608562` | `0.910941` | `0.752626` | `0.8086` | `—` | `2942.327` / `2965.704` / `2991.285` | `1260/16` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-f-8t` | `3992` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 8 | `mkl` | `qr` | `0.697248` | `1.198062` | `1.230201` | `0.5668` | `1.124535` | `2925.888` / `2965.327` / `3004.561` | `2514/30` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-c64-f-8t` | `3992` | `EVO-X2` | 16 | `1024x64` | `c64` | `f` | 8 | `mkl` | `qr_factor` | `0.545423` | `0.951091` | `0.486305` | `1.1216` | `—` | `2925.888` / `2965.327` / `3004.561` | `2514/30` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-c-1t` | `3987` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 1 | `mkl` | `qr` | `0.711286` | `1.384798` | `skipped` | `—` | `0.801233` | `2965.861` / `2972.091` / `2985.344` | `241/4` | PASS | ok | — |
| `qr-1024x64-f64-c-1t` | `3987` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 1 | `mkl` | `qr_factor` | `0.460116` | `1.163851` | `skipped` | `—` | `—` | `2965.861` / `2972.091` / `2985.344` | `241/4` | PASS | ok | — |
| `qr-1024x64-f64-c-4t` | `3988` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 4 | `mkl` | `qr` | `0.477375` | `1.992169` | `skipped` | `—` | `0.641270` | `2941.691` / `2966.184` / `2992.905` | `945/19` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-c-4t` | `3988` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 4 | `mkl` | `qr_factor` | `0.364387` | `1.932875` | `skipped` | `—` | `—` | `2941.691` / `2966.184` / `2992.905` | `945/19` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-c-8t` | `3989` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 8 | `mkl` | `qr` | `0.482855` | `2.052197` | `skipped` | `—` | `0.630981` | `2916.645` / `2964.378` / `2998.443` | `1898/22` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-c-8t` | `3989` | `EVO-X2` | 16 | `1024x64` | `f64` | `c` | 8 | `mkl` | `qr_factor` | `0.339059` | `1.966079` | `skipped` | `—` | `—` | `2916.645` / `2964.378` / `2998.443` | `1898/22` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-f-1t` | `3984` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 1 | `mkl` | `qr` | `0.582163` | `0.670770` | `1.187873` | `0.4901` | `0.739868` | `2968.918` / `2973.197` / `2989.824` | `316/3` | PASS | ok | — |
| `qr-1024x64-f64-f-1t` | `3984` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 1 | `mkl` | `qr_factor` | `0.343280` | `0.438257` | `0.483185` | `0.7105` | `—` | `2968.918` / `2973.197` / `2989.824` | `316/3` | PASS | ok | — |
| `qr-1024x64-f64-f-4t` | `3985` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 4 | `mkl` | `qr` | `0.392458` | `0.607872` | `0.438107` | `0.8958` | `0.583332` | `2934.649` / `2967.259` / `2990.572` | `1217/15` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-f-4t` | `3985` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 4 | `mkl` | `qr_factor` | `0.300981` | `0.525404` | `0.228353` | `1.3181` | `—` | `2934.649` / `2967.259` / `2990.572` | `1217/15` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-f-8t` | `3986` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 8 | `mkl` | `qr` | `0.371229` | `0.690529` | `0.311190` | `1.1929` | `0.565133` | `2912.843` / `2965.499` / `3005.352` | `2448/32` | PASS | ok | Our harness did not pin the vendor workers for these rows. |
| `qr-1024x64-f64-f-8t` | `3986` | `EVO-X2` | 16 | `1024x64` | `f64` | `f` | 8 | `mkl` | `qr_factor` | `0.304670` | `0.587232` | `0.167275` | `1.8214` | `—` | `2912.843` / `2965.499` / `3005.352` | `2448/32` | PASS | ok | Our harness did not pin the vendor workers for these rows. |

Every cell records `harness_sha=cde6f6f044d7393df505073282959873a6764221` in `cells/*.tsv`; that harness contains no vendor worker pinning (it does not include #380, `fd59dd5f`/`2465e01f`), and no cell record has a `vendor_workers=` line, so the cells count as **not pinned**. The 1T rows stand on their own and remain as recorded; the 4T and 8T rows carry the notice above, are not comparable to a vendor-pinned run, and no conclusion is drawn from their vendor ratios.

Raw recorded rows: `cells/*.tsv` (24 cells × 24 rows per cell: 3 AA repeats × 8 recorded rows per repeat — 3 `qr_factor` backend rows and 5 `qr` rows including the colmat/faer api-inclusive clocks; C-order cells have 6 `lapack-mkl` rows per cell declared `skipped`) and `cells/*.meta.json` (guard/frequency metadata); machine-readable summary: `summary.tsv`.

## Conclusion

All 24 QR cells completed guard-PASS. The 4T and 8T rows are **not pinned** (harness `cde6f6f0`, no `vendor_workers=` line) and carry the notice above; no conclusion is drawn from them, including the `qr_factor` 8T `1.0531×` comparison or any 4T/8T vendor ratio. On the 1T rows, `4096x256` f64 F (column-major) `qr_factor` is `0.5628×` MKL and `qr` is `0.5058×`; on `1024x64` f64 F, `qr_factor` is `0.7105×` and `qr` is `0.4901×`. The `tensor4all/colmat-rs#82` acceptance bar (`colmat/MKL <= 1.00` at 8T on `4096x256 f64 F`) is not evaluated from these unpinned 4T/8T rows and remains open for a pinned 4T/8T recording; the numbers do not cover an MKL comparison for C-order cells (vendor skipped).

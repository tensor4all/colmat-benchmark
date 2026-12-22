# `svd-thin-271` Acceptance Measurement (`colmat-rs#372` / `#271`)

- Measured `colmat-rs` revision: `b2b8eefe3e0a5007264f548f2d9338c6a62780b8`
- Profile: `evo2-zen5-16c-smt-off` (AMD Ryzen AI MAX+ 395, 16 logical CPUs, SMT off, boost=0, governor=performance, 3.0 GHz cap)
- Frozen protocol: `--prime-ms 250 --reps 5 --aa 3 --statistic median`, `PINNED_RETRIES=8`, observer pinned outside measured L3 domain (`1T`: measured `0` / observer `8-15`; `4T`: measured `0-3` / observer `8-15`; `8T`: measured `0-7` / observer `8-15`).
- One cell per `sbatch --exclusive` job on partition `perf` (no `candidate_compare.py`).

## Block A — `svd_thin` `f64` `n=32,64` × 1/4/8T (`colmat <= openblas`) — 6/6 PASS

| job_id | cell_id | dtype | n | T | colmat (ms) | ref (`ref_label`) (ms) | colmat/ref | openblas (ms) | pureblas (ms) | min/med MHz | gov/boost | verdict |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `782` | `A-f64-n32-1t` | `f64` | 32 | 1 | `0.095937` | `0.115536` (`openblas`) | `0.8304` | `0.115536` | `—` | `2985.400` / `2992.872` | `performance` / `0` | **PASS** |
| `783` | `A-f64-n32-4t` | `f64` | 32 | 4 | `0.098707` | `0.115307` (`openblas`) | `0.8560` | `0.115307` | `—` | `2954.566` / `2975.457` | `performance` / `0` | **PASS** |
| `784` | `A-f64-n32-8t` | `f64` | 32 | 8 | `0.097077` | `0.114947` (`openblas`) | `0.8445` | `0.114947` | `—` | `2938.847` / `2970.416` | `performance` / `0` | **PASS** |
| `785` | `A-f64-n64-1t` | `f64` | 64 | 1 | `0.364989` | `0.407317` (`openblas`) | `0.8961` | `0.407317` | `—` | `2982.750` / `2988.286` | `performance` / `0` | **PASS** |
| `786` | `A-f64-n64-4t` | `f64` | 64 | 4 | `0.303151` | `0.418327` (`openblas`) | `0.7247` | `0.418327` | `—` | `2929.765` / `2967.014` | `performance` / `0` | **PASS** |
| `787` | `A-f64-n64-8t` | `f64` | 64 | 8 | `0.302030` | `0.421417` (`openblas`) | `0.7167` | `0.421417` | `—` | `2947.279` / `2966.827` | `performance` / `0` | **PASS** |

## Block B — `svd_thin` `f64` `n=96,128` × 1T (`colmat <= pureblas`) — 0/2 PASS

| job_id | cell_id | dtype | n | T | colmat (ms) | ref (`ref_label`) (ms) | colmat/ref | openblas (ms) | pureblas (ms) | min/med MHz | gov/boost | verdict |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `788` | `B-f64-n96-1t` | `f64` | 96 | 1 | `0.796075` | `0.703179` (`pureblas`) | `1.1321` | `0.965291` | `0.703179` | `2979.842` / `2987.276` | `performance` / `0` | **FAIL** |
| `789` | `B-f64-n128-1t` | `f64` | 128 | 1 | `1.444735` | `1.252502` (`pureblas`) | `1.1535` | `1.870382` | `1.252502` | `2982.569` / `2986.410` | `performance` / `0` | **FAIL** |

## Block C — `svd_thin` `c64` `n=32,64` × 1/4/8T (`colmat <= openblas`, parity <=1.0x) — 6/6 PASS

| job_id | cell_id | dtype | n | T | colmat (ms) | ref (`ref_label`) (ms) | colmat/ref | openblas (ms) | pureblas (ms) | min/med MHz | gov/boost | verdict |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `790` | `C-c64-n32-1t` | `c64` | 32 | 1 | `0.121146` | `0.150616` (`openblas`) | `0.8043` | `0.150616` | `—` | `2982.715` / `2987.658` | `performance` / `0` | **PASS** |
| `791` | `C-c64-n32-4t` | `c64` | 32 | 4 | `0.121136` | `0.150745` (`openblas`) | `0.8036` | `0.150745` | `—` | `2942.376` / `2969.849` | `performance` / `0` | **PASS** |
| `792` | `C-c64-n32-8t` | `c64` | 32 | 8 | `0.124017` | `0.151776` (`openblas`) | `0.8171` | `0.151776` | `—` | `2943.816` / `2965.677` | `performance` / `0` | **PASS** |
| `793` | `C-c64-n64-1t` | `c64` | 64 | 1 | `0.524334` | `0.652890` (`openblas`) | `0.8031` | `0.652890` | `—` | `2981.572` / `2986.910` | `performance` / `0` | **PASS** |
| `794` | `C-c64-n64-4t` | `c64` | 64 | 4 | `0.407257` | `0.658840` (`openblas`) | `0.6181` | `0.658840` | `—` | `2944.115` / `2968.336` | `performance` / `0` | **PASS** |
| `795` | `C-c64-n64-8t` | `c64` | 64 | 8 | `0.409117` | `0.658810` (`openblas`) | `0.6210` | `0.658810` | `—` | `2896.799` / `2970.169` | `performance` / `0` | **PASS** |

## Block D (Guard) — `svd_thin` `f64`/`c64` `n=256` × 1/4/8T (no regression vs recorded baseline) — 6/6 PASS

| job_id | cell_id | dtype | n | T | colmat (ms) | ref (`ref_label`) (ms) | colmat/ref | openblas (ms) | pureblas (ms) | min/med MHz | gov/boost | verdict |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| `796` | `D-f64-n256-1t` | `f64` | 256 | 1 | `6.933373` | `8.166330` (`baseline_7b9ad9af`) | `0.8490` | `10.072174` | `—` | `2972.544` / `2987.177` | `performance` / `0` | **PASS** |
| `797` | `D-f64-n256-4t` | `f64` | 256 | 4 | `4.092631` | `4.893950` (`baseline_7b9ad9af`) | `0.8363` | `9.292939` | `—` | `2930.421` / `2975.140` | `performance` / `0` | **PASS** |
| `798` | `D-f64-n256-8t` | `f64` | 256 | 8 | `3.792591` | `4.546387` (`baseline_7b9ad9af`) | `0.8342` | `9.448314` | `—` | `2924.176` / `2976.834` | `performance` / `0` | **PASS** |
| `799` | `D-c64-n256-1t` | `c64` | 256 | 1 | `13.615784` | `15.426719` (`baseline_7b9ad9af`) | `0.8826` | `22.118857` | `—` | `2967.594` / `2983.688` | `performance` / `0` | **PASS** |
| `800` | `D-c64-n256-4t` | `c64` | 256 | 4 | `6.345513` | `7.389957` (`baseline_7b9ad9af`) | `0.8587` | `16.268281` | `—` | `2927.096` / `2976.696` | `performance` / `0` | **PASS** |
| `801` | `D-c64-n256-8t` | `c64` | 256 | 8 | `5.471809` | `6.396273` (`baseline_7b9ad9af`) | `0.8555` | `15.664463` | `—` | `2920.596` / `2981.579` | `performance` / `0` | **PASS** |


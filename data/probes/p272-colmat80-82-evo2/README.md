# p272.2: evo2 measurements for `tensor4all/colmat-rs#80` and `tensor4all/colmat-rs#82`

Status: in progress — measurements at `colmat-rs` `main` `8b04bff659eb62fd895f97126b6db6ca30f26ef3` are being collected on `evo2` through `campaign-submit`.

## Pinned revisions

- `colmat-rs` main HEAD: `8b04bff659eb62fd895f97126b6db6ca30f26ef3`
- upstream `faer` (`faer-v0.24.4`): `0539947ffb757a739d7e703a7d2fa0c792a909c1`
- harness (`colmat-benchmark` main): `bb94d6fa42d24042bb49a4455042845ffb3b4e51`

## Planned scope

- `colmat-rs#82`: `qr_factor`/`qr`, `4096x256` (primary) and `1024x64`, `f64`/`c64`, F/C, 1T/4T/8T, MKL arm in the same session.
- `colmat-rs#80` (evo2 part only; Team32 excluded): AVX-512 correctness (default vs `x86-v4`), Team8 bar (`>= 4x` best 1T time at `n >= 256`), Seq vs PfaPack Fortran within 5%, `n = 64/128/256/512/1024`, Seq and held teams 4/8.

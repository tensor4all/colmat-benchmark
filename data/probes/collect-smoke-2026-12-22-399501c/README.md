# Collection smoke check of `colmat-probe collect` at `399501c6`

**Not publishable timings.** This shows only that collection and import work
(shared CPU host, no timing protocol of record). No row may be quoted as a
measurement.

- Code: `399501c6f33ecf5aa9858b55bb5daf27199969df`, one default `colmat-probe collect`
  (all sets), x86-64 AVX2 host without AVX-512.
- Archive: `evidence/bundle.tar.zst`, 386632 bytes, sha256
  `92d1f067dd5f701c3e4d0dc5e02d0dcba5fe982cfac2be87568ef45d75e3f2fd`
- Content digest: `8964af1e5e7e5a18ee914f84d5cc2271d4bec539a9f2705372298ef185b46d3d`
- Records: 222. `self_check.quiet` is false (`gemm.128^3@1` drifted).

## Reproduce the importer results

From the repository root (needs `zstd`):

```sh
B=data/probes/collect-smoke-2026-12-22-399501c/evidence/bundle.tar.zst
sha256sum "$B"
python3 scripts/probe_import.py validate "$B"
python3 scripts/probe_import.py replay "$B" --out target/replay-399501c
python3 scripts/probe_import.py candidate "$B" --out target/candidate-399501c
```

Expected: `validate` reports `valid: true`, 222 records, 3 skipped cells;
`replay` reports 222 records and 222 rows; `candidate` reports `no-change`,
0 proposed exceptions, 14 rows.

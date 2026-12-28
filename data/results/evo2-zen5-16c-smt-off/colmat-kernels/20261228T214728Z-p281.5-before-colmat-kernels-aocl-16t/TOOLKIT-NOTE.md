# Toolkit commit note (p281.5 retry, job 8740)

This run used `campaign-toolkit` `764e66540baf6577ccf2da340e620173637961b9` on harness
`eb5509c3976afe7b48d8090cf6605e40765cc2b8` (whose `requirements.txt` pins
`cdbe6febaeecc363dfd4d95be544605a28571e2e`).

Job 8738 with toolkit `cdbe6fe` failed its #187 rehearsal before timing:
`threads.allocation.ok is false: 16T: 4 of 16 cells reported no Cpus_allowed_list`. The cause was a
recorder gap in campaign-toolkit: the verify path merged hidden part CSVs with `_merge_csv_parts` but
did not call `_consolidate_sidecars`, so the four verify cells kept `.verify-...part0.csv.affinity`
and had no `verify-*.csv.affinity`. The allocation judge was correct; this was not a validation bug.
`campaign-toolkit#209` (`35278e70fc23344d17043a7528b4e31fd6e709d4`) calls `_consolidate_sidecars` in
the verify path and adds the rehearsal test; it is in campaign-toolkit main
`4d1ddd57e37a5748c0761515bbd9e92e73308748`. Job 8740 reran the cell with `764e665` (the pin the p281.5
branch already uses) and completed both arms with `threads.allocation.ok: true` (16/16 cells).

# Toolkit commit note (owner 2026-12-28, event $kfWg774EkCJXSZTRNj7U12gktNvlrbaZTJXDYzDf2y4)

This run (job `8589`, `large-openblas` 16T) used `campaign-toolkit`
`764e66540baf6577ccf2da340e620173637961b9`, not the `requirements.txt` pin
`cdbe6febaeecc363dfd4d95be544605a28571e2e` (12 commits newer); the whole round
8569-8592 was recorded on this one toolkit version.

At `cdbe6feb` the #187 rehearsal (`e736472f`) reports "8 of 32 cells reported no
Cpus_allowed_list", whereas `run.yaml` of job 8589 shows `threads.allocation.ok: true`
with the declared 16T CPU set (12 cells). The run therefore used `764e665`.

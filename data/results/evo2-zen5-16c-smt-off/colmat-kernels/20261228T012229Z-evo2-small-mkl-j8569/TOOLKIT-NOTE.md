# Toolkit commit note (owner 2026-12-28, event $wk3A4bagCIhoXWB3ntoraBVpO34VkxPzIxBZazbHIQw)

This run used `campaign-toolkit` `764e66540baf6577ccf2da340e620173637961b9`, not the
`requirements.txt` pin `cdbe6febaeecc363dfd4d95be544605a28571e2e` (12 commits newer).

At `cdbe6feb` the #187 rehearsal (`e736472f`) reports "8 of 32 cells reported no
Cpus_allowed_list", whereas `run.yaml` of job 8569 shows the allocation check ok (32/32)
(`threads.allocation.ok: true`, `cells: 32`). Jobs 8570 and 8571 likewise record
`threads.allocation.ok: true` with 32 cells each. The run therefore used `764e665`.

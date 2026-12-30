# p376.2: colmat-rs#519 thin SVD f64 quiet-host before/after rows on evo2

Before = `f62ce33db86be6751e3e5af2af8f556543c341da` (colmat-rs#519 base on main),
after = `2b2022165329d085d252799685661298edb0f731` (colmat-rs#519 head).

Status: in progress — evo2 chain `10055`-`10057` submitted (build parent `afterok`, 4T then 8T cells `afterany`), waiting for the node behind another slot's `p177.6` chain.

Attempt 1 (`10043`-`10045`) failed in build job `10043` at the stage-probe compile (`*s[i]`/`*u[(i,j)]`/`*v[(i,j)]` on `f64`); cells `10044` and `10045` were cancelled. Fixed in commit `1e94942d`; both probes were built and run once on evo2 before resubmitting.

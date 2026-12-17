# p100 measurement plan (evo2 Zen 5)

- p100.1: colmat-rs #372 before (b65d7808) / after (268d7f26), release profile, threads 1/4/8/16
  with cpu sets 0 / 0-3 / 0-7 / 0-15 as recorded below; the profile now places 1T on CPU 8
  (observer 0-7) instead of the housekeeping CPU 0, and measure.py reads the row from the profile,
  one vendor arm (OpenBLAS).
- p100.2: colmat-rs #281, colmat-rs #315, tcontract-rs #159; one Slurm job each on `perf`
  (<=30 min), threads 1/4/8/16, MHz and governor/boost recorded per job.

# Timing blockers observed at 2026-12-25T15:57Z (2026-12-26 00:57 JST)

The correctness and SIMD-dispatch checks in `REPORT.md` ran and passed. The timed cells
(Seq vs pfapack Fortran, Team 4/8 bars on evo; Team 32 on a quiet >=32-physical-core host)
were not started because the required hosts failed the campaign's power/quiet-host gates.

## evo (the assigned host for the bars and AVX-512 measurement)

The worker slot runs on `shinaoka-EVO-X1Pro` (`AMD Ryzen AI 9 HX 470`, 12 physical cores,
SMT off, `Cpus_allowed_list = 4-11`). At 2026-12-25T15:57Z:

```text
$ cat /sys/devices/system/cpu/cpufreq/boost
1
$ for c in 4 5 6 7 8 9 10 11; do cat /sys/devices/system/cpu/cpu$c/cpufreq/boost; done
1 1 1 1 1 1 1 1
$ cat /sys/devices/system/cpu/cpu4/cpufreq/scaling_governor
performance
$ ls -l /sys/devices/system/cpu/cpufreq/boost
-rw-r--r-- 1 root root 4096 Dec 10 18:30 /sys/devices/system/cpu/cpufreq/boost
$ sudo -n true
sudo: a password is required
$ cat /proc/loadavg
3.25 4.43 4.04 1/1187 484364
```

ACPI CPPC feedback counters show 1.5785x-1.5919x nominal delivered since boot on CPUs 4-11
(`/sys/devices/system/cpu/cpu{4..11}/acpi_cppc/feedback_ctrs` against `reference_perf`/`nominal_perf`),
so the per-CPU boost switches are not a stale global request: boost is actually in force. The
recorder's boost gate (`scripts/record_run.py` / campaign_toolkit `require_boost_disabled`) refuses
this host, and the brief forbids running a benchmark with boost on. The switch is root-owned and
cannot be disabled from this slot without a password. Other worker slots were also active on
CPUs 4-11 (a `rustc` at ~156% CPU on CPU 4 at 00:40Z), so the host was not quiet either.

## broccoli (Team 32, 64 physical cores)

Reached over SSH from this evo slot through primerose:

```text
$ ssh -i ~/.ssh/id_ed25519_lab -o IdentitiesOnly=yes shinaoka@192.168.100.20 \
    'ssh -o BatchMode=yes broccoli "hostname; nproc; cat /proc/loadavg; \
      cat /sys/devices/system/cpu/cpufreq/boost; \
      cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"'
broccoli
64
46.95 47.10 47.33 25/2240 1852295
1
schedutil
```

`sinfo -N` from primerose showed `broccoli` with `60/64` CPUs allocated; boost is on and the
governor is `schedutil`, not `performance`. The recorder refuses this host for both reasons.

## keyaki (same EPYC 7702P 64-core model, boost off)

```text
$ ssh ... primerose 'ssh -o BatchMode=yes keyaki "hostname; nproc; cat /proc/loadavg; \
    cat /sys/devices/system/cpu/cpufreq/boost; \
    cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor"'
keyaki
64
33.86 32.91 30.72 25/1806 849136
0
performance
```

Power state is usable, but keyaki is not quiet: `sinfo -N` showed `40/64` CPUs allocated and the
load average was ~34. An `--exclusive` Slurm job (required by the brief) cannot start until all
other jobs on the node finish; `squeue` showed pending jobs ahead of any new request.

## primerose (64 physical cores)

```text
$ ssh ... primerose 'cat /proc/loadavg; cat /sys/devices/system/cpu/cpu0/cpufreq/scaling_governor; \
    cat /sys/devices/system/cpu/cpu0/cpufreq/boost'
13.56 14.58 17.54 21/2877 1332780
schedutil
1
```

`sinfo -N` showed `20/64` CPUs allocated. Boost on, governor `schedutil`, not quiet.

## evo2 (16 physical cores, boost off; queue blocked)

```text
$ ssh -o BatchMode=yes evo2 'squeue -o "%i %T %M %l %R" | head; sinfo -N -o "%N %T %C"'
JOBID STATE TIME TIME_LIMIT NODELIST(REASON)
3777 PENDING 0:00 50:00 (Nodes required for job are DOWN, DRAINED or reserved for jobs in higher priority partitions)
3778 PENDING 0:00 50:00 (Priority)
3783 PENDING 0:00 45:00 (Priority)
3784 PENDING 0:00 45:00 (Priority)
3838 PENDING 0:00 3:00 (Dependency)
...
NODELIST STATE CPUS(A/I/O/T)
EVO-X2 allocated 16/0/0/16
```

evo2 has boost=0 and governor `performance`, but it has 16 physical cores (below the >=32-core
requirement for Team 32) and its single node was allocated with a pending queue, including
another worker's `p284.1-colmat427` job and a weekly queue.

## wasabi (idle, but not >=32 physical cores)

`sinfo -N` from primerose showed `wasabi` idle with `32` logical CPUs, `ThreadsPerCore=2`
(16 physical cores, SMT on). The issue requires a host with at least 32 physical cores, so it does
not qualify. Its power state was not checked further; SSH from primerose was refused
(`Permission denied (publickey,password)`).

## Not done because of these blockers

- Timed Seq vs pfapack Fortran comparison at `n = 64/128/256/512/1024` (`f64`, `c64`).
- Timed held Team 4 / Team 8 bars at the same sizes.
- Timed Team 32 scaling on a quiet >=32-physical-core host.
- Timed default-vs-`x86-v4` comparison on evo.

The non-timing correctness and SIMD-dispatch evidence at the pinned revision is in `REPORT.md`
and `results/smoke-correctness.csv`.

## Slurm `--exclusive` dry-run results (2026-12-25T16:05Z)

On the shared hosts reachable from primerose, partition `cpu` (nodes `broccoli,keyaki`) and
`cpu-prime` (`primerose`) declare `MaxCPUsPerNode=60` on 64-CPU nodes. A required
`--exclusive` allocation therefore fails the scheduler's own dry run:

```text
$ ssh ... primerose 'sbatch --test-only --partition=cpu --nodelist=keyaki --exclusive \
    -c 32 -t 00:05:00 --wrap "hostname"'
allocation failure: Requested node configuration is not available
$ ssh ... primerose 'sbatch --test-only --partition=cpu -N 1 -n 1 -c 32 --exclusive \
    -t 00:05:00 --wrap "hostname"'
allocation failure: Requested node configuration is not available
$ ssh ... primerose 'scontrol show partition cpu | grep MaxCPUsPerNode'
   MaxCPUsPerNode=60 MaxCPUsPerSocket=UNLIMITED
$ ssh ... primerose 'sbatch --test-only --partition=cpu-prime -N 1 -n 1 -c 32 --exclusive \
    -t 00:05:00 --wrap "hostname"'
allocation failure: Requested node configuration is not available
```

A non-exclusive 16-CPU dry run on `cpu-prime` is estimated to start on 2026-12-28:

```text
$ ssh ... primerose 'sbatch --test-only --partition=cpu-prime -N 1 -n 1 -c 16 \
    -t 00:05:00 --wrap hostname'
sbatch: Job 17416 to start at 2026-12-28T04:42:10 using 16 processors on nodes primerose in partition cpu-prime
```

On `evo2`, the partition has no `MaxCPUsPerNode` cap, but the node is 16 CPUs (below 32) and the
queue's dry run is four hours out:

```text
$ ssh -o BatchMode=yes evo2 'sbatch --test-only --partition=perf --exclusive -c 16 \
    -t 00:05:00 --wrap "hostname"'
sbatch: Job 3868 to start at 2026-12-26T04:41:01 using 16 processors on nodes EVO-X2 in partition perf
$ ssh -o BatchMode=yes evo2 'sbatch --test-only --partition=bench -N 1 -n 1 -c 16 --exclusive \
    -t 00:05:00 --wrap hostname'
sbatch: Job 3869 to start at 2026-12-26T04:41:01 using 16 processors on nodes EVO-X2 in partition bench
```

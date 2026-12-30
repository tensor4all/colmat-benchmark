#!/usr/bin/env python3
"""Pick idle CPUs inside one L3 domain, or check that given CPUs are idle.

This copy lives in the harness repository, not in the measured library: faer has
no `benchmarks/` directory and the fork's AGENTS.md forbids adding one. It is the
copy from `tensor4all/tlinalg-rs` `benchmarks/scripts/idle_cpus.py` at c5d1d61f
(see docs/provenance.md), itself adapted from `tensor4all/tprims-rs`
`benchmarks/scripts/idle_cpus.py` (MIT, Copyright (c) 2026 Lukas Devos and
tensor4all contributors). The one deliberate difference from that upstream is in
`check`: it expands the given CPUs with every CPU sharing their last-level cache,
because a busy peer - an SMT sibling or a core in the same L3 domain - contends for
the cache the measured cores are using, and a measured set that fills only part of
its domain would otherwise leave that contention invisible. Upstream checked only
the listed logical CPUs.

PERFORMANCE_TIPS.md (Performance-Sensitive Tests And Benchmarks) requires the
measured process to be pinned to cores of one L3 domain that are idle
immediately before and after each measurement; "idle" is a `/proc/stat` busy
fraction over a few seconds. This script implements that observation on
Linux with the standard library only.

    idle_cpus.py pick N [--seconds S] [--max-busy F]   # prints e.g. 8,9,10,11
    idle_cpus.py check CPUS [--seconds S] [--max-busy F] [--own PID ...] [--dry-run]
    idle_cpus.py resolve CPUS [--json]                 # print measured, checked and observer CPUs
    idle_cpus.py who CPUS --own PID [--own PID ...] [--seconds S]  # processes using CPUS: own vs foreign

`pick` exits 2 when no L3 domain has N idle CPUs; `check` exits 1 when a CPU
or one of its siblings is busy. Both exit 3 off Linux (CPU affinity is
Linux-only): record that pinning was unavailable instead. `resolve` and
`check --dry-run` only print what would be measured, checked and left to the
observer from live topology, and read neither /proc/stat nor anything that
needs Linux. A busy `check` and the `who` diagnostic name processes by pid and
comm only (the program name, no user, no command line, no path), split into
this run's own tree and foreign processes; each group is sorted busiest-first
and capped at SUMMARY_LIMIT. `who` attributes threads over a short tick-delta
window: a wait-state thread (D/I/S) on a measured CPU that actually used CPU is
named, not every sleeping daemon whose last CPU happened to be there; with
`--seconds 0` only instantaneous R/D threads on the measured CPUs are named.

`check --own` takes this run's own process tree - the pids given, and every process below them: the
recorder, the wrapper, this checker - out of the time it judges (#231). A row whose measured set is
every online CPU has no CPU left to put the observer on, so the observer's own CPU time would
otherwise reject the very cell it is observing. The own tree's CPU time over the window is
subtracted from the CPU each of its threads last ran on, never more than that CPU was busy;
whatever is still above the threshold rejects the row, so a foreign process on a measured CPU is
still busy and still rejects it.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import time
from pathlib import Path

DEFAULT_SECONDS = 3.0
DEFAULT_MAX_BUSY = 0.05
WHO_SECONDS = 0.5  # short tick-delta window for the exit-75 `who` diagnostic


def parse_cpu_list(text: str) -> list[int]:
    """`0-3,8,10-11` -> [0, 1, 2, 3, 8, 10, 11]."""
    cpus: list[int] = []
    for part in text.strip().split(","):
        if not part:
            continue
        if "-" in part:
            lo, hi = part.split("-")
            cpus.extend(range(int(lo), int(hi) + 1))
        else:
            cpus.append(int(part))
    return cpus


def read_times(root: Path) -> dict[int, tuple[int, int]]:
    """Per-CPU (busy, total) jiffies from `proc/stat`."""
    out: dict[int, tuple[int, int]] = {}
    for line in (root / "proc/stat").read_text().splitlines():
        head, *fields = line.split()
        if not head.startswith("cpu") or head == "cpu":
            continue
        v = [int(x) for x in fields]
        idle = v[3] + (v[4] if len(v) > 4 else 0)  # idle + iowait
        total = sum(v[:8])  # guest time is already inside user/nice
        out[int(head[3:])] = (total - idle, total)
    return out


def busy_fractions(root: Path, seconds: float, sleep=time.sleep) -> dict[int, float]:
    a = read_times(root)
    sleep(seconds)
    b = read_times(root)
    frac: dict[int, float] = {}
    for cpu, (busy1, tot1) in b.items():
        busy0, tot0 = a.get(cpu, (busy1, tot1))
        dt = tot1 - tot0
        frac[cpu] = (busy1 - busy0) / dt if dt > 0 else 0.0
    return frac


def l3_domains(root: Path, cpus: list[int]) -> list[list[int]]:
    """Distinct L3 domains (cache index3 shared_cpu_list), lowest CPU first."""
    seen: dict[tuple[int, ...], None] = {}
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list"
        dom = tuple(parse_cpu_list(p.read_text())) if p.exists() else (cpu,)
        seen.setdefault(dom, None)
    return sorted((list(d) for d in seen), key=lambda d: d[0])


def format_cpu_list(cpus) -> str:
    """[0, 1, 2, 3, 12] -> `0-3,12`."""
    out: list[list[int]] = []
    for cpu in sorted(set(cpus)):
        if out and cpu == out[-1][1] + 1:
            out[-1][1] = cpu
        else:
            out.append([cpu, cpu])
    return ",".join(str(lo) if lo == hi else f"{lo}-{hi}" for lo, hi in out)


def online_cpus(root: Path) -> list[int]:
    p = root / "sys/devices/system/cpu/online"
    return parse_cpu_list(p.read_text()) if p.exists() else []


def live_observer(root: Path, measured: list[int]) -> list[int]:
    """Every online CPU outside the L3 domains (and SMT siblings) the measured CPUs touch."""
    touched: set[int] = set(with_cache_peers(root, measured))
    for cpu in measured:
        touched.update(siblings(root, cpu))
    for dom in l3_domains(root, measured):
        touched.update(dom)
    return [c for c in online_cpus(root) if c not in touched]


def resolve(root: Path, cpus: list[int]) -> dict:
    """What a pinned run measures, what its idle gate checks and where the observer belongs."""
    observer = live_observer(root, cpus)
    checked = with_cache_peers(root, cpus)
    return {"measured": cpus, "peers_checked": [c for c in checked if c not in cpus],
            "idle_gate": checked, "observer": observer,
            "source": "live topology"}


def print_resolution(res: dict, out=None) -> None:
    out = sys.stdout if out is None else out
    print(f"measured cpus:   {format_cpu_list(res['measured'])}", file=out)
    print(f"idle gate:       {format_cpu_list(res['idle_gate'])} "
          f"(cache peers checked: {format_cpu_list(res['peers_checked']) or 'none'})", file=out)
    print(f"observer cpus:   {format_cpu_list(res['observer']) or '(none on this host)'}", file=out)
    print(f"derived from:    {res['source']}", file=out)


def siblings(root: Path, cpu: int) -> list[int]:
    """The hardware threads sharing `cpu`'s physical core, `cpu` itself included."""
    p = root / f"sys/devices/system/cpu/cpu{cpu}/topology/thread_siblings_list"
    return parse_cpu_list(p.read_text()) if p.exists() else [cpu]


def with_cache_peers(root: Path, cpus: list[int]) -> list[int]:
    """`cpus` expanded with every CPU sharing their last-level cache (SMT siblings included)."""
    out: set[int] = set()
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/cache/index3/shared_cpu_list"
        out.update(parse_cpu_list(p.read_text()) if p.exists() else siblings(root, cpu))
    return sorted(out)


def primary_threads(root: Path, cpus: list[int]) -> list[int]:
    """One hardware thread per physical core (the lowest sibling)."""
    keep = []
    for cpu in cpus:
        p = root / f"sys/devices/system/cpu/cpu{cpu}/topology/thread_siblings_list"
        sib = parse_cpu_list(p.read_text()) if p.exists() else [cpu]
        if cpu == min(sib):
            keep.append(cpu)
    return keep


def pick(root: Path, n: int, frac: dict[int, float], max_busy: float) -> list[int] | None:
    """The first n idle primary CPUs of the L3 domain with the most idle ones."""
    best: list[int] | None = None
    for dom in l3_domains(root, sorted(frac)):
        idle = [c for c in primary_threads(root, dom) if frac.get(c, 1.0) <= max_busy]
        if len(idle) >= n and (best is None or len(idle) > len(best)):
            best = idle
    return None if best is None else best[:n]


def parse_stat(text: str) -> tuple[str, str, int, int, int]:
    """`/proc/.../stat` -> (comm, state, ppid, last cpu, utime+stime).

    comm may contain spaces and parentheses; the ticks are the thread's own CPU time in USER_HZ
    jiffies, the unit `proc/stat` reports in too, so the two can be subtracted.
    """
    head, _, tail = text.rpartition(")")
    f = tail.split()  # f[0] state (3), f[1] ppid (4), f[11] utime (14), f[12] stime (15), f[36] processor (39)
    return head.partition("(")[2], f[0], int(f[1]), int(f[36]), int(f[11]) + int(f[12])


def is_own(pid: int, own: list[int] | tuple[int, ...], ppids: dict[int, int]) -> bool:
    """Is `pid` one of `own`, or a process below one of them (its subtree)?"""
    seen = 0
    while pid > 1 and seen < 64:
        if pid in own:
            return True
        pid, seen = ppids.get(pid, 0), seen + 1
    return False


def threads(root: Path) -> list[tuple[int, int, str, str, int, int, int]]:
    """(pid, tid, comm, state, ppid, last cpu, utime+stime) of every thread readable under `proc`.

    Reads `proc/<pid>/stat` (for the process's parent), `proc/<pid>/task/<tid>/stat` (for the
    thread); a thread or process that exits mid-scan is skipped. The parent is read in the *same*
    pass as the thread list, so the own-tree walk below cannot use a parent map from a different
    instant and misattribute a recycled pid (#185).
    """
    proc = root / "proc"
    if not proc.is_dir():
        return []
    out = []
    for pdir in proc.iterdir():
        if not pdir.is_dir() or not pdir.name.isdigit():
            continue
        pid = int(pdir.name)
        try:
            ppid = parse_stat((pdir / "stat").read_text())[2]
        except (OSError, IndexError, ValueError):
            ppid = None
        try:
            tasks = list((pdir / "task").iterdir())
        except OSError:
            continue
        for t in tasks:
            try:
                comm, state, parent, cpu, ticks = parse_stat((t / "stat").read_text())
            except (OSError, IndexError, ValueError):
                continue
            out.append((pid, int(t.name), comm, state, ppid if ppid is not None else parent,
                        cpu, ticks))
    return out


def parent_map(rows) -> dict[int, int]:
    """pid -> parent pid from one `threads()` scan (the map and the thread list share an instant)."""
    return {pid: ppid for pid, _, _, _, ppid, _, _ in rows if ppid is not None}


def own_threads(rows, own: list[int]) -> dict[int, tuple[int, int]]:
    """tid -> (last cpu, utime+stime) for every thread of this run's own process tree."""
    ppids = parent_map(rows)
    return {tid: (cpu, ticks) for pid, tid, _, _, _, cpu, ticks in rows
            if is_own(pid, own, ppids)}


SUMMARY_LIMIT = 5  # processes named per group (own, foreign) in each attribution line


def _sanitize_comm(text: str) -> str:
    """One line: whitespace and control characters collapsed."""
    return re.sub(r"[\s\x00-\x1f\x7f-\x9f]+", " ", text).strip()


def _comm(root: Path, pid: int, fallback: str) -> str:
    """The process's program name from `/proc/<pid>/comm`, never its command line."""
    try:
        text = (root / f"proc/{pid}/comm").read_text(encoding="utf-8", errors="replace")
    except OSError:
        text = fallback
    return _sanitize_comm(text) or "?"


def _capped_entries(entries: list[str], label: str) -> str:
    """`; `-joined first SUMMARY_LIMIT entries plus an explicit remainder count."""
    text = "; ".join(entries[:SUMMARY_LIMIT])
    rest = len(entries) - SUMMARY_LIMIT
    if rest > 0:
        text = f"{text}; {rest} more {label}" if text else f"{rest} more {label}"
    return text


def _attribution(root: Path, busy_cpus, before_rows, after_rows, own=()):
    own = set(own)
    busy_cpus = set(busy_cpus)
    ppids = parent_map(after_rows)
    before = {tid: (cpu, ticks) for _, tid, _, _, _, cpu, ticks in before_rows}
    usage: dict[int, int] = {}
    comms: dict[int, str] = {}
    attributed_cpus: set[int] = set()
    for pid, tid, comm, _state, _ppid, cpu, ticks in after_rows:
        prev = before.get(tid)
        used = ticks - (prev[1] if prev else 0)
        if used <= 0 or (cpu not in busy_cpus and not (prev and prev[0] in busy_cpus)):
            continue
        if cpu in busy_cpus:
            attributed_cpus.add(cpu)
        if prev and prev[0] in busy_cpus:
            attributed_cpus.add(prev[0])
        usage[pid] = usage.get(pid, 0) + used
        if pid not in comms or tid == pid:
            comms[pid] = comm
    mine, foreign = [], []
    for pid, _used in sorted(usage.items(), key=lambda kv: -kv[1]):
        entry = f"{pid} {_comm(root, pid, comms[pid])}"
        (mine if is_own(pid, own, ppids) else foreign).append(entry)
    return mine, foreign, sorted(busy_cpus - attributed_cpus)


def attribution_line(root: Path, busy_cpus, before_rows, after_rows, own=()) -> str:
    mine, foreign, unattributed = _attribution(root, busy_cpus, before_rows, after_rows, own)
    detail = (f"idle_cpus: running on cpus {format_cpu_list(busy_cpus)}: own tree ({len(mine)}) "
              f"[{_capped_entries(mine, 'own')}]; foreign ({len(foreign)}) "
              f"[{_capped_entries(foreign, 'foreign')}]")
    summary = []
    for label, entries in (("own", mine), ("foreign", foreign)):
        # Busiest first. Each group has its own limit, so a busy own tree cannot hide a foreign process.
        for entry in entries[:SUMMARY_LIMIT]:
            summary.append(f"{label} {entry}")
        if len(entries) > SUMMARY_LIMIT:
            summary.append(f"{len(entries) - SUMMARY_LIMIT} more {label}")
    if summary:
        line = "idle_cpus: busy cpus held by " + "; ".join(summary)
        if unattributed:
            line += f"; not attributed on cpus {format_cpu_list(unattributed)}"
    else:
        line = (f"idle_cpus: busy cpus {format_cpu_list(unattributed or busy_cpus)} "
                "not attributed (no process observed between the two snapshots)")
    return detail + "\n" + line


def own_cpu_ticks(before: dict[int, tuple[int, int]], after: dict[int, tuple[int, int]]) -> dict[int, int]:
    """The own tree's CPU time (jiffies) per CPU: the CPU each thread last ran on when the window closed.

    A thread that did not exist when the window opened contributes nothing; one that migrated within
    the window is charged to where it ended, which `check_cpus` clamps to what that CPU was busy.
    """
    out: dict[int, int] = {}
    for tid, (cpu, ticks) in after.items():
        used = ticks - before.get(tid, (cpu, ticks))[1]
        if used > 0:
            out[cpu] = out.get(cpu, 0) + used
    return out


def busy_threads_line(root: Path, cpu_list: str, own: list[int], exclude=(),
                      seconds: float = 0.0, sleep=time.sleep) -> str:
    """One line naming processes using the measured CPUs: `pid comm`, own tree first, then foreign.

    With `seconds > 0` two `threads()` snapshots are taken over that window and threads in any state
    R/D/I/S that actually used CPU (ticks increased) on a measured CPU are named, so a wait-state
    grep that burned CPU is evidence (#439) while an idle daemon that merely last ran there is not.
    With `seconds == 0` only threads currently in R/D on a measured CPU are named. Each group is
    sorted busiest-first and capped at SUMMARY_LIMIT. `exclude` names pids that are the observer
    itself (the `who` process lists /proc; naming its own thread under "own tree" is noise, not
    evidence, #185). The closing `threads()` scan supplies both the threads and the parent map, so
    they describe the same instant.
    """
    cpus = set(with_cache_peers(root, parse_cpu_list(cpu_list)))
    skip = set(exclude)
    before_rows = threads(root)
    if seconds > 0:
        sleep(seconds)
        after_rows = threads(root)
    else:
        after_rows = before_rows
    ppids = parent_map(after_rows)
    before = {tid: (cpu, ticks) for _, tid, _, _, _, cpu, ticks in before_rows}
    usage: dict[int, int] = {}
    comms: dict[int, str] = {}
    allowed = ("R", "D") if seconds <= 0 else ("R", "D", "I", "S")
    for pid, tid, comm, state, _ppid, cpu, ticks in after_rows:
        if pid in skip or state not in allowed:
            continue
        if seconds > 0:
            prev = before.get(tid)
            prev_cpu = prev[0] if prev else cpu
            used = ticks - (prev[1] if prev else 0)
            if used <= 0 or (cpu not in cpus and prev_cpu not in cpus):
                continue
        else:
            if cpu not in cpus:
                continue
            used = 0
        usage[pid] = usage.get(pid, 0) + used
        if pid not in comms or tid == pid:
            comms[pid] = comm
    ordered = sorted(usage, key=lambda pid: (-usage[pid], pid))
    entries = [(pid, _comm(root, pid, comms[pid])) for pid in ordered]
    mine = [f"{pid} {comm}" for pid, comm in entries if is_own(pid, own, ppids)]
    foreign = [f"{pid} {comm}" for pid, comm in entries if not is_own(pid, own, ppids)]
    return (f"idle_cpus: running on cpus {cpu_list}: own tree ({len(mine)}) "
            f"[{_capped_entries(mine, 'own')}]; foreign ({len(foreign)}) "
            f"[{_capped_entries(foreign, 'foreign')}]")


def check_cpus(root: Path, cpu_list: str, seconds: float, max_busy: float,
               own: list[int] | tuple[int, ...] = (), sleep=time.sleep, out=None) -> int:
    """The idle verdict for `cpu_list`: 0 when quiet, 1 when a measured CPU or a cache peer is busy.

    This run's own process tree (`own`) is not foreign load (#231): its CPU time over the window is
    taken out of what the CPU it last ran on was busy, and never more than that CPU was busy.
    Everything else stays: a foreign process's time is not ours to subtract, so a CPU still above
    the threshold after the exclusion rejects the row.
    """
    out = sys.stderr if out is None else out
    requested = parse_cpu_list(cpu_list)
    cpus = with_cache_peers(root, requested)
    before_rows = threads(root)
    before = own_threads(before_rows, list(own))
    t0 = read_times(root)
    sleep(seconds)
    t1 = read_times(root)
    after_rows = threads(root)
    mine = own_cpu_ticks(before, own_threads(after_rows, list(own)))
    frac: dict[int, float] = {}
    excused: dict[int, float] = {}
    for c in cpus:
        mark = "" if c in requested else " (cache peer)"
        if c not in t1:
            frac[c] = 1.0  # a CPU whose time cannot be read is not evidence that it was idle
            print(f"cpu{c} busy=1.000 unreadable{mark}", file=out)
            continue
        busy1, tot1 = t1[c]
        busy0, tot0 = t0.get(c, (busy1, tot1))
        dt = tot1 - tot0
        raw = (busy1 - busy0) / dt if dt > 0 else 0.0
        own_frac = min(mine.get(c, 0), busy1 - busy0) / dt if dt > 0 else 0.0
        frac[c] = raw - own_frac
        if own_frac > 0:
            excused[c] = own_frac
        own_note = f" own={own_frac:.3f}" if own_frac > 0 else ""
        print(f"cpu{c} busy={raw:.3f}{own_note}{mark}", file=out)
    if excused:
        print(f"idle_cpus: excluded this run's own tree from the verdict (#231): "
              f"{sum(excused.values()):.3f} of a core on cpus {sorted(excused)}", file=out)
    busy = sorted(c for c in cpus if frac.get(c, 1.0) > max_busy)
    if busy:
        print(f"idle_cpus: busy CPUs {busy}", file=out)
        print(attribution_line(root, busy, before_rows, after_rows, own), file=out)
        return 1
    return 0


def main(argv: list[str] | None = None, root: Path = Path("/"), sleep=time.sleep) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("who", help="name threads using CPUS, split into own tree and foreign (#183, #439)")
    w.add_argument("arg", help="a CPU list")
    w.add_argument("--own", type=int, action="append", default=[], help="a pid whose subtree is this run's own")
    w.add_argument("--seconds", type=float, default=WHO_SECONDS,
                   help="tick-delta window; 0 names only instantaneous R/D threads")
    for name in ("pick", "check"):
        p = sub.add_parser(name)
        p.add_argument("arg", help="number of CPUs (pick) or a CPU list (check)")
        p.add_argument("--seconds", type=float, default=DEFAULT_SECONDS)
        p.add_argument("--max-busy", type=float, default=DEFAULT_MAX_BUSY)
        if name == "check":
            p.add_argument("--own", type=int, action="append", default=[],
                           help="a pid whose subtree is this run's own, not foreign load (#231)")
            p.add_argument("--dry-run", action="store_true", help="only print what would be checked")
    r = sub.add_parser("resolve", help="print the measured, checked and observer CPU sets without measuring")
    r.add_argument("arg", help="a CPU list (live topology)")
    r.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if a.cmd == "resolve":
        res = resolve(root, parse_cpu_list(a.arg))
        if a.json:
            print(json.dumps({k: (format_cpu_list(v) if isinstance(v, list) else v) for k, v in res.items()}))
        else:
            print_resolution(res)
        return 0
    if a.cmd == "check" and a.dry_run:
        print_resolution(resolve(root, parse_cpu_list(a.arg)))
        return 0
    if not (root / "proc/stat").exists() or (root == Path("/") and not sys.platform.startswith("linux")):
        print("idle_cpus: not Linux; CPU pinning is unavailable on this host", file=sys.stderr)
        return 3
    if a.cmd == "who":
        print(busy_threads_line(root, a.arg, a.own, exclude=(os.getpid(),),
                                seconds=a.seconds, sleep=sleep), file=sys.stderr)
        return 0
    if a.cmd == "check":
        return check_cpus(root, a.arg, a.seconds, a.max_busy, a.own, sleep)
    frac = busy_fractions(root, a.seconds, sleep)
    got = pick(root, int(a.arg), frac, a.max_busy)
    if got is None:
        print(f"idle_cpus: no L3 domain has {a.arg} idle CPUs (max busy {a.max_busy})", file=sys.stderr)
        return 2
    print(",".join(map(str, got)))
    return 0

if __name__ == "__main__":
    sys.exit(main())

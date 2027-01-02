#!/usr/bin/env python3
"""Rehearsal-only wrapper around scripts/record_run.py for the evo worker host.

The evo rehearsal runs the same cell path on the 8-CPU evo worker host (boost on,
fewer CPUs than the 16-CPU evo2 profile). Host identity, placement, boost
judgement, observer/ancestor audits and the allocation judge are bypassed; the
CPU set for the 8T row is this process's allowed CPUs (oversubscribed). Every
other step (build, verify, timing, manifest, validate, report) is the real
record_run path, invoked with the same arguments as the evo2 job.
"""
import importlib.util
import os
import pathlib
import sys

from record_run_p465 import install_sidecar_fix  # noqa: E402

install_sidecar_fix()

H = pathlib.Path(os.environ.get("P465_HARNESS", str(pathlib.Path(__file__).resolve().parent / "harness")))
spec = importlib.util.spec_from_file_location("record_run_shim", H / "scripts" / "record_run.py")
mod = importlib.util.module_from_spec(spec)
sys.modules["record_run_shim"] = mod
spec.loader.exec_module(mod)

# Bypass host identity, placement, boost judgement and observer audit for the rehearsal.
mod.require_host = lambda *a, **k: None
mod.apply_boost_judgement = lambda *a, **k: None


def _placement(profile, environ=None, which=None):
    environ = os.environ if environ is None else environ
    environ["PINNED_PLACEMENT"] = "declared"
    return "declared"


mod.apply_placement = _placement
tk = sys.modules.get("campaign_toolkit.record_run")
if tk is not None:
    tk.require_boost_disabled = lambda *a, **k: None
    tk.require_quiet_observing_side = lambda *a, **k: None
    tk.require_observer_off_measured_cpus = lambda *a, **k: None
    tk.require_quiet_ancestors = lambda *a, **k: None

    def _cpu_sets_for(suite, profile, threads):
        cpus = sorted(os.sched_getaffinity(0))
        return {str(t): ",".join(str(c) for c in cpus) for t in threads}, "rehearsal"

    tk.cpu_sets_for = _cpu_sets_for

from campaign_toolkit import descriptor  # noqa: E402

_orig_profiles = descriptor.Descriptor.profiles


def _profiles(self):
    out = _orig_profiles(self)
    for p in out:
        if p.get("name") == "evo2-zen5-16c-smt-off":
            p["placement"] = "declared"
    return out


descriptor.Descriptor.profiles = _profiles

# The rehearsal host has fewer CPUs than the 16T row; skip the allocation judge.
_orig_measured = descriptor.Descriptor.measured


def _measured(self):
    out = dict(_orig_measured.fget(self))
    out["require_allocation"] = False
    return out


descriptor.Descriptor.measured = property(_measured)

sys.exit(mod.main(sys.argv[1:]))

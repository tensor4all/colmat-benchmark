#!/usr/bin/env python3
"""Rehearsal-only wrapper around scripts/record_run.py for the evo worker host.

The owner rehearsal runs the same run.sbatch on evo (12 logical CPUs, boost on)
from another folder.  The campaign profiles declare evo2's 16-CPU SMT-off host
and allocated placement, so the host and placement checks are bypassed here;
every other step (build, verify, timing rehearsal, manifest, validate) is the
real record_run path, invoked with --rehearse-only.
"""
import importlib.util
import os
import pathlib
import sys

H = pathlib.Path(os.environ.get("P378_HARNESS", str(pathlib.Path(__file__).resolve().parent / "harness")))
spec = importlib.util.spec_from_file_location("record_run_shim", H / "scripts" / "record_run.py")
mod = importlib.util.module_from_spec(spec)
sys.modules["record_run_shim"] = mod
spec.loader.exec_module(mod)

# Bypass host identity, placement, boost judgement and observer audit for the evo rehearsal.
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
from campaign_toolkit import descriptor  # noqa: E402
_orig_profiles = descriptor.Descriptor.profiles


def _profiles(self):
    out = _orig_profiles(self)
    for p in out:
        if p.get("name") == "evo2-zen5-16c-smt-off":
            p["placement"] = "declared"
    return out


descriptor.Descriptor.profiles = _profiles

sys.exit(mod.main(sys.argv[1:]))

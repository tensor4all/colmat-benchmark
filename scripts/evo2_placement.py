"""PINNED_PLACEMENT for the Python runners, resolved by `evo2_resolve_placement` (scripts/evo2/common.sh).

The runners hold no copy of the placement: the profile in the harness's benchmarks/profiles.yaml decides,
and an ambient PINNED_PLACEMENT that contradicts it is refused, exactly as in the sbatch wrappers.
"""

from __future__ import annotations

import os
import pathlib
import subprocess
import sys

COMMON_SH = pathlib.Path(__file__).resolve().parent / "evo2" / "common.sh"


def resolve_placement(harness: pathlib.Path, profile: str, env: dict[str, str] | None = None) -> str:
    """Return the placement of `profile` as declared by `harness`; exit with the shell's refusal otherwise."""
    script = 'source "$1"; evo2_resolve_placement "$2" "$3" "$4" >&2; printf %s "$PINNED_PLACEMENT"'
    proc = subprocess.run(
        ["bash", "-c", script, "_", str(COMMON_SH), str(harness), profile, sys.executable],
        env=dict(os.environ if env is None else env),
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        raise SystemExit(f"ERROR: cannot resolve PINNED_PLACEMENT for profile {profile!r}: {proc.stderr.strip()}")
    sys.stderr.write(proc.stderr)
    return proc.stdout

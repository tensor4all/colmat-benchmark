"""The registry lock tracks the version declared by the measured pin."""
import subprocess
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FORK = ROOT / "extern/colmat"


class ColmatPinTests(unittest.TestCase):
    @unittest.skipUnless(FORK.is_dir(), "run scripts/setup_extern_deps.sh first (done in CI)")
    def test_lock_matches_pinned_commit(self):
        rev, = (line for line in (ROOT / "pins/colmat.rev").read_text().splitlines()
                if line.strip() and not line.startswith("#"))
        manifest = subprocess.check_output(
            ["git", "-C", str(FORK), "show", f"{rev}:faer/Cargo.toml"], text=True,
        )
        pinned = tomllib.loads(manifest)["package"]["version"]
        lock = tomllib.loads((ROOT / "Cargo.lock").read_text())
        self.assertEqual([pkg["version"] for pkg in lock["package"] if pkg["name"] == "colmat"],
                         [pinned], f"Cargo.lock must match pins/colmat.rev ({rev})")

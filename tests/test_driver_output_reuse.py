import os
from pathlib import Path
import subprocess
import tempfile
import unittest


RUN = Path(__file__).resolve().parents[1] / "driver-bench" / "run.sh"


class DriverOutputReuse(unittest.TestCase):
    def test_second_run_refuses_before_building_or_writing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            # Stop the first invocation at its first build; no Cargo or network.
            cargo = root / "cargo"
            cargo.write_text('#!/bin/sh\necho fake-build >> "$BUILD_LOG"\nexit 17\n')
            cargo.chmod(0o755)
            log = root / "builds"
            env = dict(os.environ, PATH=f"{root}:{os.environ['PATH']}", BUILD_LOG=str(log))
            out = root / "run"
            out.mkdir()

            def run():
                return subprocess.run(["bash", str(RUN), str(out)], env=env, text=True, capture_output=True)

            self.assertEqual(run().returncode, 17)
            for name in ("samples.jsonl", "manifest.json", "summary.md", ".hidden"):
                (out / name).write_text(f"previous {name}\n")
            result = run()
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stderr.strip(), f"driver-bench/run.sh: refusing non-empty output directory: {out}")
            # A directory from the old driver lacks the claim; hidden entries still count.
            (out / ".driver-bench-run").rmdir()
            result = run()
            self.assertEqual(result.returncode, 1)
            self.assertIn("refusing non-empty output directory", result.stderr)
            self.assertFalse((out / ".driver-bench-run").exists())
            self.assertEqual(log.read_text(), "fake-build\n")
            for name in ("samples.jsonl", "manifest.json", "summary.md", ".hidden"):
                self.assertEqual((out / name).read_text(), f"previous {name}\n")

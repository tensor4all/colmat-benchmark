import argparse
import contextlib
import io
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import probe_perm_copy as probe


def executable(path, script):
    path.write_text("#!/bin/sh\n" + script, encoding="utf-8")
    path.chmod(0o755)
    return path


class TestPermCopyDisassembly(unittest.TestCase):
    def test_objdump_fallback(self):
        for label, instruction, checked, ok in (
            ("_perm_copy_transpose", "ret", True, True),
            ("_perm_copy_transpose_extra", "ret", False, False),
            ("_perm_copy_transpose", "bl _memmove", True, False),
        ):
            with self.subTest(label=label, instruction=instruction), tempfile.TemporaryDirectory() as td:
                root = Path(td)
                executable(
                    root / "objdump",
                    'case "$2" in --disassemble=*) exit 1;; esac\n'
                    f"printf '%s\\n' '{label}:' '0000000100001234\t{instruction}' "
                    "'_another_function:' '0000000100001238\tbl _memcpy'\n",
                )
                with patch.dict(os.environ, PATH=td):
                    result = probe.check_transpose_symbol(root / "binary")
                self.assertIs(result["checked"], checked)
                self.assertIs(result["ok"], ok)

    def test_llvm_objdump_without_objdump(self):
        with tempfile.TemporaryDirectory() as td, patch.dict(os.environ, PATH=td):
            root = Path(td)
            executable(
                root / "llvm-objdump",
                '[ "$1" = -d ] || exit 1\n'
                "printf '%s\\n' '0000000100001234 <_perm_copy_transpose>:' '100001234: ret'\n",
            )
            result = probe.check_transpose_symbol(root / "binary")
            self.assertIs(result["checked"], True)
            self.assertIs(result["ok"], True)

    def test_self_test_reports_skip_and_runs_guard(self):
        output = io.StringIO()
        with tempfile.TemporaryDirectory() as td, patch.dict(os.environ, PATH=td):
            root = Path(td)
            binary = executable(root / "binary", 'printf \'%s\\n\' \'{"ok": true}\'\n')
            args = argparse.Namespace(out=root / "out", target_cpu=None, binary=str(binary))
            with patch.object(probe, "harness_revision", return_value=("fixture", False)):
                with contextlib.redirect_stdout(output):
                    self.assertEqual(probe.run_self_test(args), 0)
            with self.assertRaisesRegex(probe.ProbeError, "disassembly check failed"):
                probe.rust_self_test(binary)
        self.assertIn("SKIP transpose anti-memcpy disassembly:", output.getvalue())
        self.assertIn('"host_root_refused_non_dry"', output.getvalue())

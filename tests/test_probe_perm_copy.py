import argparse
import contextlib
import io
import json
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


RAW_ROW = {
    "element_bytes": 8,
    "elements": 512,
    "buffer_bytes": 8192,
    "run_len_elements": 512,
    "src_stride_elements": 1,
    "rows": 0,
    "cols": 0,
    "samples_ns": [100.0, 101.0],
    "correctness": True,
    "isa": "x86_64+avx2",
    "checksum": "abc",
}


def write_host(root: Path, *, cpufreq: bool, mhz: str = "1996.197") -> None:
    base = root / "sys" / "devices" / "system" / "cpu"
    base.mkdir(parents=True)
    (base / "cpufreq").mkdir()  # ohtaka exposes this empty directory, with no controls
    (base / "online").write_text("0-1\n", encoding="utf-8")
    (root / "proc").mkdir(parents=True)
    (root / "proc" / "cpuinfo").write_text(
        f"processor\t: 0\ncpu MHz\t\t: {mhz}\nprocessor\t: 1\ncpu MHz\t\t: {mhz}\n",
        encoding="utf-8",
    )
    if cpufreq:
        for cpu in (0, 1):
            cpf = base / f"cpu{cpu}" / "cpufreq"
            cpf.mkdir(parents=True)
            (cpf / "scaling_governor").write_text("performance\n", encoding="utf-8")
            (cpf / "scaling_cur_freq").write_text("1996197\n", encoding="utf-8")
        (base / "cpufreq" / "boost").write_text("0\n", encoding="utf-8")


def write_fake_binary(path: Path, *, end_cpuinfo: Path | None = None, end_mhz: str = "") -> Path:
    row = json.dumps(RAW_ROW, sort_keys=True)
    update = ""
    if end_cpuinfo is not None:
        update = (
            f"cat > {end_cpuinfo} <<'EOF'\n"
            f"processor\t: 0\ncpu MHz\t\t: {end_mhz}\n"
            f"processor\t: 1\ncpu MHz\t\t: {end_mhz}\n"
            "EOF\n"
        )
    return executable(
        path,
        'case " $* " in *" --self-test "*) printf \'%s\\n\' \'{"self_test": true, "ok": true}\'; exit 0;; esac\n'
        'out=""; aff=""\n'
        'while [ $# -gt 0 ]; do\n'
        '  case "$1" in --out) out="$2"; shift 2;; --affinity-out) aff="$2"; shift 2;; *) shift;; esac\n'
        'done\n'
        f"printf '%s\\n' '{row}' > \"$out\"\n"
        'printf \'Cpus_allowed_list: 0\\n\' > "$aff"\n'
        + update
        + "exit 0\n",
    )


def probe_args(host_root: Path, out: Path, binary: Path, *, record_mode=None):
    return argparse.Namespace(
        dry_run=False,
        self_test=False,
        out=str(out),
        binary=str(binary),
        target_cpu=None,
        patterns="contiguous",
        sizes_bytes="4096",
        reps=1,
        prime_ms=0,
        host_root=str(host_root),
        record_mode=record_mode,
    )


class TestPermCopyRecordMode(unittest.TestCase):
    def test_unrecorded_cpufreq_records_on_cpufreqless_host(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            host = root / "host"
            write_host(host, cpufreq=False, mhz="1996.197")
            out = root / "out"
            binary = write_fake_binary(root / "fakebin", end_cpuinfo=host / "proc" / "cpuinfo", end_mhz="2196.197")
            args = probe_args(host, out, binary, record_mode="unrecorded-cpufreq")
            with patch.object(probe, "rust_self_test", return_value={"ok": True}), \
                 patch.object(probe, "harness_revision", return_value=("a" * 40, False)), \
                 patch.dict(os.environ, {probe.RECORD_MODE_ENV: "guarded", "SLURM_JOB_PARTITION": "i8cpu"}):
                self.assertEqual(probe.run_probe(args), 0)
            rows = [json.loads(line) for line in (out / "records.jsonl").read_text().splitlines()]
            self.assertEqual(len(rows), 1)
            row = rows[0]
            self.assertEqual(row["cpufreq"], "unrecorded (boost state unknown)")
            self.assertEqual(row["record_mode"], "unrecorded-cpufreq")
            self.assertEqual(row["host"], os.uname().nodename)
            self.assertEqual(row["partition"], "i8cpu")
            self.assertEqual(row["nproc"], row["nproc_all"])
            self.assertEqual(row["harness_sha"], "a" * 40)
            self.assertEqual(row["mhz_start"]["median"], 1996.197)
            self.assertEqual(row["mhz_end"]["median"], 2196.197)
            manifest = json.loads((out / "manifest.json").read_text())
            self.assertEqual(manifest["record_mode"], "unrecorded-cpufreq")
            self.assertTrue(manifest["measurement"])

    def test_env_selects_unrecorded_cpufreq(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            host = root / "host"
            write_host(host, cpufreq=False)
            out = root / "out"
            binary = write_fake_binary(root / "fakebin")
            args = probe_args(host, out, binary)
            with patch.object(probe, "rust_self_test", return_value={"ok": True}), \
                 patch.object(probe, "harness_revision", return_value=("b" * 40, False)), \
                 patch.dict(os.environ, {probe.RECORD_MODE_ENV: "unrecorded-cpufreq"}):
                self.assertEqual(probe.run_probe(args), 0)
            row = json.loads((out / "records.jsonl").read_text().splitlines()[0])
            self.assertEqual(row["cpufreq"], "unrecorded (boost state unknown)")

    def test_cpufreqless_host_without_flag_still_exits_2(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            host = root / "host"
            write_host(host, cpufreq=False)
            out = root / "out"
            binary = write_fake_binary(root / "fakebin")
            args = probe_args(host, out, binary)
            with patch.object(probe, "rust_self_test", return_value={"ok": True}), \
                 patch.object(probe, "harness_revision", return_value=("c" * 40, False)), \
                 patch.dict(os.environ, {probe.RECORD_MODE_ENV: ""}):
                with self.assertRaisesRegex(probe.ProbeError, "quiet-host guard refused recording"):
                    probe.run_probe(args)
            self.assertFalse((out / "records.jsonl").exists())

    def test_host_with_cpufreq_sysfs_cannot_use_mode(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            host = root / "host"
            write_host(host, cpufreq=True)
            out = root / "out"
            binary = write_fake_binary(root / "fakebin")
            args = probe_args(host, out, binary, record_mode="unrecorded-cpufreq")
            with patch.object(probe, "rust_self_test", return_value={"ok": True}), \
                 patch.object(probe, "harness_revision", return_value=("d" * 40, False)), \
                 patch.dict(os.environ, {probe.RECORD_MODE_ENV: ""}):
                with self.assertRaisesRegex(probe.ProbeError, "no cpufreq sysfs"):
                    probe.run_probe(args)
            self.assertFalse(out.exists())

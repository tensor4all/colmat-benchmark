"""The patch-resolution preflight must keep reporting and recovering, not just refuse.

`build_for_faer_rev.sh` refuses to build when a `[patch]` would be ignored, which is correct — but an
earlier version discarded cargo's own error, so a checkout whose dependency set was newer than the
local cargo cache looked like a resolution bug. The preflight now retries once online after printing
cargo's message. Nothing in CI runs that script, so this test pins both branches with a stub `cargo`,
including a mutation of the retry path (replacing it with `exit 1`, the old behaviour) that must fail.
"""
from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PREFLIGHT = REPO / "scripts" / "faer_patch_preflight.sh"

STUB = """#!/usr/bin/env bash
printf '%s\\n' "$*" >> "$STUB_LOG"
# Behave like the real cargo for the one argument this script must get right: --manifest-path
# takes a manifest file, so a directory has to be refused, not silently accepted by the stub.
manifest=""
prev=""
for arg in "$@"; do
    if [ "$prev" = "--manifest-path" ]; then manifest="$arg"; fi
    prev="$arg"
done
if [ -z "$manifest" ]; then
    echo "error: --manifest-path is required" >&2
    exit 1
fi
if [ -d "$manifest" ]; then
    echo "error: the manifest-path must be a path to a Cargo.toml file, not a directory: $manifest" >&2
    exit 101
fi
if [[ "$*" == *"--offline"* && "${STUB_OFFLINE:-fail}" == "fail" ]]; then
    printf '%s\n' "${STUB_OFFLINE_MSG:-error: failed to download t4a-gemm v0.20.1}" >&2
    exit 101
fi
if [[ "$*" != *"--offline"* && "${STUB_ONLINE:-ok}" == "fail" ]]; then
    printf '%s\n' "${STUB_ONLINE_MSG:-error: no route to crates.io}" >&2
    exit 101
fi
cat "$STUB_METADATA"
"""


class PreflightTests(unittest.TestCase):
    def setUp(self):
        self.directory = tempfile.TemporaryDirectory()
        self.root = Path(self.directory.name)
        self.bin = self.root / "bin"
        self.bin.mkdir()
        cargo = self.bin / "cargo"
        cargo.write_text(STUB)
        cargo.chmod(cargo.stat().st_mode | stat.S_IEXEC)
        self.log = self.root / "calls.log"
        self.manifest = self.root / "Cargo.toml"
        self.manifest.write_text("[workspace]\n")
        self.fork = self.root / "fork" / "faer" / "Cargo.toml"
        self.upstream = self.root / "upstream" / "faer" / "Cargo.toml"
        for path in (self.fork, self.upstream):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text("[package]\n")
        self.metadata = self.root / "metadata.json"
        self.write_metadata(fork=self.fork, upstream=self.upstream)

    def tearDown(self):
        self.directory.cleanup()

    def write_metadata(self, *, fork, upstream):
        self.metadata.write_text(json.dumps({"packages": [
            {"name": "colmat", "manifest_path": str(fork)},
            {"name": "faer", "manifest_path": str(upstream)},
        ]}))

    def run_preflight(self, *, offline="fail", online="ok", script=PREFLIGHT,
                      offline_msg=None, online_msg=None):
        environment = dict(os.environ)
        if offline_msg is not None:
            environment["STUB_OFFLINE_MSG"] = offline_msg
        if online_msg is not None:
            environment["STUB_ONLINE_MSG"] = online_msg
        environment["PATH"] = f"{self.bin}:{environment['PATH']}"
        environment["STUB_LOG"] = str(self.log)
        environment["STUB_METADATA"] = str(self.metadata)
        environment["STUB_OFFLINE"] = offline
        environment["STUB_ONLINE"] = online
        return subprocess.run(
            ["bash", str(script), "--manifest", str(self.manifest),
             "--fork-manifest", str(self.fork), "--upstream-manifest", str(self.upstream),
             "--config", 'patch.crates-io.colmat.path="x"',
             "--config", 'patch.crates-io.faer.path="y"'],
            capture_output=True, text=True, env=environment,
        )

    def calls(self):
        return self.log.read_text().splitlines() if self.log.exists() else []

    def test_an_offline_resolution_that_works_never_touches_the_network(self):
        result = self.run_preflight(offline="ok")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertNotIn("retrying online", result.stderr)
        self.assertEqual(len(self.calls()), 1)
        self.assertIn("--offline", self.calls()[0])
        # Rule 2 of test-double-fidelity: assert the recorded argv, not just "it returned".
        self.assertIn(f"--manifest-path {self.manifest}", self.calls()[0])
        # The patch arguments are the whole point of the preflight: if the caller stops forwarding
        # them, cargo resolves the registry crate and the comparison would compare the wrong thing.
        self.assertIn("--config patch.crates-io.colmat.path=", self.calls()[0])

    def test_a_cache_miss_prints_cargos_own_error_and_retries_online(self):
        result = self.run_preflight(offline="fail", online="ok")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("failed to download", result.stderr)
        self.assertIn("retrying online", result.stderr)
        self.assertEqual(len(self.calls()), 2)
        self.assertNotIn("--offline", self.calls()[1])
        # The retry must keep the patch arguments. Without this assertion, deleting them from the
        # second call left the suite green while the retry silently resolved the registry copy.
        self.assertIn('--config patch.crates-io.colmat.path=', self.calls()[1])
        self.assertIn('--config patch.crates-io.faer.path=', self.calls()[1])

    def test_both_attempts_failing_is_reported_with_the_cause(self):
        result = self.run_preflight(offline="fail", online="fail")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("failed to download", result.stderr)
        self.assertIn("no route to crates.io", result.stderr)
        self.assertIn("cargo metadata failed", result.stderr)

    def test_a_checkout_that_is_not_the_resolved_one_is_refused_with_the_next_step(self):
        self.write_metadata(fork=self.root / "registry" / "colmat" / "Cargo.toml",
                            upstream=self.upstream)
        result = self.run_preflight(offline="ok")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("would link colmat from", result.stderr)
        self.assertIn("widening the range alone does not", result.stderr)

    def test_a_directory_given_as_the_manifest_is_refused_before_cargo_runs(self):
        result = subprocess.run(
            ["bash", str(PREFLIGHT), "--manifest", str(self.root),
             "--fork-manifest", str(self.fork), "--upstream-manifest", str(self.upstream)],
            capture_output=True, text=True, env={**os.environ, "PATH": f"{self.bin}:{os.environ['PATH']}"},
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("must be a Cargo.toml path", result.stderr)
        self.assertFalse(self.log.exists(), "cargo was invoked with an unusable manifest path")

    def test_a_relative_manifest_is_accepted(self):
        """`Cargo.toml` is a path cargo accepts; the pattern must not demand a slash."""
        result = subprocess.run(
            ["bash", str(PREFLIGHT), "--manifest", "Cargo.toml",
             "--fork-manifest", str(self.fork), "--upstream-manifest", str(self.upstream),
             "--config", 'patch.crates-io.colmat.path="x"',
             "--config", 'patch.crates-io.faer.path="y"'],
            capture_output=True, text=True, cwd=self.root,
            env={**os.environ, "PATH": f"{self.bin}:{os.environ['PATH']}", "STUB_LOG": str(self.log),
                 "STUB_METADATA": str(self.metadata)},
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(self.calls())

    def test_the_retry_never_diagnoses_the_error(self):
        """Whatever cargo said, the script prints it and reports the outcome, not a guess."""
        for message in ("error: failed to download t4a-gemm v0.20.1",
                        "error: failed to select a version for `demo`",
                        "error: unable to update file:///tmp/dep",
                        "error: expected `]` in /tmp/network/Cargo.toml"):
            with self.subTest(message=message):
                if self.log.exists():
                    self.log.unlink()
                result = self.run_preflight(offline="fail", online="fail",
                                            offline_msg=message, online_msg=message)
                self.assertNotEqual(result.returncode, 0)
                self.assertIn(message, result.stderr, "cargo's own message must be shown")
                self.assertIn("cargo metadata failed twice", result.stderr)
                for guess in ("resolution error", "download problem", "not something the network can fix"):
                    self.assertNotIn(guess, result.stderr, f"the script guessed: {guess}")
                self.assertEqual(len(self.calls()), 2)

    def test_a_legacy_package_cannot_satisfy_the_colmat_check(self):
        self.metadata.write_text(json.dumps({"packages": [
            {"name": "t4a-faer", "manifest_path": str(self.fork)},
            {"name": "faer", "manifest_path": str(self.upstream)},
        ]}))
        result = self.run_preflight(offline="ok")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("would link colmat from None", result.stderr)

    def test_the_upstream_check_is_not_decorative(self):
        """Both measured crates are compared; only checking the fork would pass an upstream mix-up."""
        self.write_metadata(fork=self.fork, upstream=self.root / "wrong" / "faer" / "Cargo.toml")
        result = self.run_preflight(offline="ok")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("would link faer from", result.stderr)

    def test_the_caller_passes_a_manifest_not_a_directory(self):
        """The extraction made the call site an interface; that is the bug this test pins.

        `build_for_faer_rev.sh` used to hand `--project "$PROJECT_DIR"` to a flag that became
        `--manifest-path`, which real cargo rejects.  Running the whole build here would need a
        toolchain, so assert on the invocation the script writes.
        """
        caller = (REPO / "scripts" / "build_for_faer_rev.sh").read_text()
        self.assertIn('build_manifest="$build_workspace/Cargo.toml"', caller)
        self.assertIn('--manifest "$build_manifest"', caller)
        self.assertNotIn('--project "$PROJECT_DIR"', caller)

    def test_removing_the_online_retry_makes_this_suite_fail(self):
        """The regression the reviewer asked for: mutate the retry to `exit 1` and watch it fail."""
        mutated = self.root / "mutated_preflight.sh"
        source = PREFLIGHT.read_text()
        pattern = re.compile(
            r"if ! cargo metadata .*?--offline.*?\n(?:.*\n)*?fi\n\n(?=python3)", re.S)
        self.assertTrue(pattern.search(source), "the offline branch moved; update this mutation")
        mutated.write_text(pattern.sub("exit 1\n\n", source, count=1))
        result = self.run_preflight(offline="fail", online="ok", script=mutated)
        # The mutation has to break a *named* assertion, not merely exit non-zero:
        #   test_a_cache_miss_prints_cargos_own_error_and_retries_online asserts return code 0
        #   and "retrying online" in stderr.  Both are what this mutation destroys.
        self.assertNotEqual(result.returncode, 0, "the retry test's `returncode == 0` still holds")
        self.assertNotIn("retrying online", result.stderr,
                         "the retry test's `retrying online` assertion still holds")


class BuildWorkspaceNarrowingTests(unittest.TestCase):
    """`build_for_faer_rev.sh` narrows its temp workspace to `fbench` so unrelated members
    (such as `colmat-probe` with `colmat = "=0.35.0"`) never break resolution."""

    def _run_build_script_with_stub_cargo(self, root_cargo_toml: str):
        import shutil
        import sys
        import tomllib

        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            proj = root / "proj"
            (proj / "scripts").mkdir(parents=True)
            (proj / "fbench").mkdir(parents=True)
            (proj / "benchmarks").mkdir(parents=True)
            for name in ("build_for_faer_rev.sh", "faer_patch_preflight.sh",
                         "check_fork_generation.sh", "build_target.py"):
                shutil.copy2(REPO / "scripts" / name, proj / "scripts" / name)
            shutil.copy2(REPO / "benchmarks" / "profiles.yaml", proj / "benchmarks" / "profiles.yaml")
            (proj / "Cargo.toml").write_text(root_cargo_toml, encoding="utf-8")
            (proj / "Cargo.lock").write_text("version = 4\n", encoding="utf-8")
            (proj / "fbench" / "Cargo.toml").write_text(
                '[package]\nname = "fbench"\nversion = "0.1.0"\n'
                '[dependencies]\ncolmat = { version = ">=0.34, <1.0", features = ["std"] }\n'
                'faer_upstream = { package = "faer", version = "0.24", features = ["std"] }\n',
                encoding="utf-8",
            )

            fork = root / "fork"
            upstream = root / "upstream"
            for repo_dir, pkg, ver in ((fork, "colmat", "0.37.0"), (upstream, "faer", "0.24.4")):
                (repo_dir / "faer" / "src" / "utils").mkdir(parents=True)
                (repo_dir / "faer" / "Cargo.toml").write_text(
                    f'[package]\nname = "{pkg}"\nversion = "{ver}"\n',
                    encoding="utf-8",
                )
                if pkg == "colmat":
                    (repo_dir / "faer" / "src" / "lib.rs").write_text(
                        "pub enum ParShape {}\n",
                        encoding="utf-8",
                    )
                    (repo_dir / "faer" / "src" / "utils" / "team.rs").write_text(
                        "pub fn with_team() {}\n",
                        encoding="utf-8",
                    )
                subprocess.run(["git", "init", "-q", str(repo_dir)], check=True)
                subprocess.run(["git", "-C", str(repo_dir), "config", "user.email", "t@example.com"], check=True)
                subprocess.run(["git", "-C", str(repo_dir), "config", "user.name", "test"], check=True)
                subprocess.run(["git", "-C", str(repo_dir), "add", "."], check=True)
                subprocess.run(["git", "-C", str(repo_dir), "commit", "-q", "-m", "init"], check=True)

            captured_manifest = root / "captured_manifest.toml"
            metadata_json = root / "metadata.json"
            metadata_json.write_text(json.dumps({"packages": [
                {"name": "colmat", "manifest_path": str((fork / "faer" / "Cargo.toml").resolve())},
                {"name": "faer", "manifest_path": str((upstream / "faer" / "Cargo.toml").resolve())},
            ]}), encoding="utf-8")

            stub_bin = root / "bin"
            stub_bin.mkdir()
            stub_cargo = stub_bin / "cargo"
            stub_cargo.write_text(
                "#!/usr/bin/env bash\n"
                "set -euo pipefail\n"
                'sub="$1"; shift\n'
                'manifest=""\n'
                'prev=""\n'
                'for arg in "$@"; do\n'
                '  if [[ "$prev" == "--manifest-path" ]]; then manifest="$arg"; fi\n'
                '  prev="$arg"\n'
                'done\n'
                'if [[ -n "$manifest" && ! -f "$STUB_CAPTURED" ]]; then\n'
                '  cp "$manifest" "$STUB_CAPTURED"\n'
                'fi\n'
                'case "$sub" in\n'
                '  update) exit 0 ;;\n'
                '  metadata) cat "$STUB_METADATA"; exit 0 ;;\n'
                '  build) mkdir -p "$CARGO_TARGET_DIR/release"; exit 0 ;;\n'
                '  *) exit 1 ;;\n'
                'esac\n',
                encoding="utf-8",
            )
            stub_cargo.chmod(stub_cargo.stat().st_mode | stat.S_IEXEC)

            out_env = root / "out.env"
            env = dict(os.environ)
            env["PATH"] = f"{stub_bin}:{env['PATH']}"
            env["FBENCH_PYTHON"] = os.environ.get("FBENCH_PYTHON", sys.executable)
            env["STUB_CAPTURED"] = str(captured_manifest)
            env["STUB_METADATA"] = str(metadata_json)
            res = subprocess.run(
                [
                    "bash", str(proj / "scripts" / "build_for_faer_rev.sh"),
                    "--checkout", str(fork),
                    "--upstream", str(upstream),
                    "--vendor", "none",
                    "--target-cpu", "default",
                    "--out", str(out_env),
                ],
                capture_output=True, text=True, env=env,
            )
            parsed = tomllib.loads(captured_manifest.read_text(encoding="utf-8")) if captured_manifest.exists() else None
            orig_after = (proj / "Cargo.toml").read_text(encoding="utf-8")
            return res, parsed, orig_after

    def test_multi_member_workspace_is_narrowed_to_fbench_only(self):
        repo_toml = (REPO / "Cargo.toml").read_text(encoding="utf-8")
        res, parsed, orig_after = self._run_build_script_with_stub_cargo(repo_toml)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertIsNotNone(parsed)
        self.assertEqual(parsed["workspace"]["members"], ["fbench"])
        self.assertIn("description", parsed["workspace"]["package"])
        self.assertEqual(orig_after, repo_toml)

    def test_multiline_members_array_is_narrowed_to_fbench_only(self):
        multiline_toml = (
            '[workspace]\n'
            'members = [\n'
            '    "fbench",\n'
            '    "colmat-probe",\n'
            ']\n'
            'resolver = "2"\n\n'
            '[workspace.package]\n'
            'description = "test"\n'
        )
        res, parsed, _ = self._run_build_script_with_stub_cargo(multiline_toml)
        self.assertEqual(res.returncode, 0, res.stderr)
        self.assertEqual(parsed["workspace"]["members"], ["fbench"])
        self.assertEqual(parsed["workspace"]["package"]["description"], "test")

    def test_workspace_without_fbench_fails_closed(self):
        bad_toml = '[workspace]\nmembers = ["colmat-probe"]\nresolver = "2"\n'
        res, parsed, _ = self._run_build_script_with_stub_cargo(bad_toml)
        self.assertNotEqual(res.returncode, 0)
        self.assertIsNone(parsed)
        self.assertIn("does not list 'fbench'", res.stderr)


if __name__ == "__main__":
    unittest.main()

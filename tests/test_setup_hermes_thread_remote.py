from __future__ import annotations

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "setup-hermes-thread-remote.py"


class SetupHermesThreadRemoteTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp_dir = tempfile.TemporaryDirectory()
        self.root = Path(self.temp_dir.name)
        self.user_home = self.root / "user-home"
        self.user_home.mkdir()
        self.source = self.root / "source-hermes"
        self.thread = self.root / "thread-hermes"
        self.workspace = self.thread / "workspace" / "thread-canary"
        self.agent_root = self.root / "hermes-agent"
        self.launch_agent = self.root / "LaunchAgents" / "ai.hermes.thread.gateway.plist"
        self._make_fixture()

    def tearDown(self) -> None:
        self.temp_dir.cleanup()

    def _make_fixture(self) -> None:
        (self.source / "plugins" / "inkbox").mkdir(parents=True)
        (self.source / "config.yaml").write_text(
            f"""cwd: {self.source / 'workspace'}
toolsets:
- hermes-cli
plugins:
  enabled:
  - inkbox-imessage
  disabled: []
file_read_max_chars: 1000
memory_char_limit: 1000
user_char_limit: 1000
"""
        )
        (self.source / "plugins" / "inkbox" / "adapter.py").write_text(
            "Identity handle owning the line (e.g. ozy)\n"
            "Idempotently register the inbound webhook subscription for ozy.\n"
            "'connect @ozy' to the inkbox triage line\n"
        )
        (self.source / "plugins" / "inkbox" / "plugin.yaml").write_text("handle: (e.g. ozy)\n")
        (self.source / "plugins" / "inkbox" / "private.pem").write_text("not-a-real-key\n")
        (self.source / "auth.json").write_text('{"source": "auth"}\n')
        (self.source / ".env").write_text(
            "EXA_API_KEY=source-exa\n"
            "INKBOX_API_KEY=source-identity-key\n"
            "SOURCE_ONLY=source-value\n"
        )

        (self.workspace / "docs" / "demo").mkdir(parents=True)
        (self.workspace / "docs" / "prompts").mkdir(parents=True)
        (self.workspace / ".hermes.md").write_text("# Hermes context\n")
        (self.workspace / "AGENTS.md").write_text("# Agent instructions\n")
        (self.workspace / "docs" / "demo" / "THREAD_DOSSIER_INDEX.md").write_text(
            "# Dossier index\n"
        )
        (self.workspace / "docs" / "prompts" / "thread-agent-tone.md").write_text(
            "# Voice\n"
        )
        (self.thread / ".env").write_text(
            "INKBOX_API_KEY=thread-identity-key\nDEST_ONLY=keep-me\n"
        )

        runtime_python = self.agent_root / "venv" / "bin" / "python"
        runtime_python.parent.mkdir(parents=True)
        runtime_python.write_text("fixture\n")

    def _command(self, *extra: str) -> list[str]:
        return [
            sys.executable,
            str(SCRIPT),
            "--source-home",
            str(self.source),
            "--thread-home",
            str(self.thread),
            "--workspace",
            str(self.workspace),
            "--agent-root",
            str(self.agent_root),
            "--launch-agent-path",
            str(self.launch_agent),
            *extra,
        ]

    def _run(self, *extra: str) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["HOME"] = str(self.user_home)
        return subprocess.run(
            self._command(*extra),
            capture_output=True,
            text=True,
            check=False,
            env=env,
        )

    def _thread_files(self) -> dict[str, bytes]:
        return {
            str(path.relative_to(self.thread)): path.read_bytes()
            for path in self.thread.rglob("*")
            if path.is_file()
        }

    def test_plan_only_does_not_write(self) -> None:
        before = self._thread_files()

        result = self._run()

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("mode=plan_only", result.stdout)
        self.assertEqual(self._thread_files(), before)
        self.assertFalse(self.launch_agent.exists())

    def test_apply_preserves_target_env_and_does_not_copy_source_secrets(self) -> None:
        result = self._run("--apply")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse((self.thread / "auth.json").exists())
        env_text = (self.thread / ".env").read_text()
        self.assertIn("INKBOX_API_KEY=thread-identity-key", env_text)
        self.assertIn("DEST_ONLY=keep-me", env_text)
        self.assertNotIn("source-exa", env_text)
        self.assertNotIn("source-value", env_text)
        self.assertFalse((self.thread / "plugins" / "inkbox" / "private.pem").exists())
        config_text = (self.thread / "config.yaml").read_text()
        self.assertIn(f"cwd: {self.workspace.resolve()}", config_text)
        self.assertIn("- spotify", config_text)
        plist_text = self.launch_agent.read_text()
        self.assertIn(str(self.agent_root.resolve()), plist_text)
        self.assertNotIn(str(self.source.resolve()), config_text + plist_text)
        self.assertNotIn("/Users/", SCRIPT.read_text())

    def test_auth_and_named_source_env_copy_are_explicit(self) -> None:
        result = self._run(
            "--apply",
            "--copy-auth",
            "--copy-source-env-key",
            "EXA_API_KEY",
        )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual((self.thread / "auth.json").read_text(), '{"source": "auth"}\n')
        env_text = (self.thread / ".env").read_text()
        self.assertIn("EXA_API_KEY=source-exa", env_text)
        self.assertNotIn("SOURCE_ONLY=source-value", env_text)

    def test_thread_specific_inkbox_key_cannot_be_inherited(self) -> None:
        result = self._run("--copy-source-env-key", "INKBOX_API_KEY")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Provision the THREAD-specific INKBOX_API_KEY", result.stderr)

    def test_apply_refuses_existing_generated_targets_without_force(self) -> None:
        config = self.thread / "config.yaml"
        config.write_text("existing\n")

        result = self._run("--apply")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("rerun with --force", result.stderr)
        self.assertEqual(config.read_text(), "existing\n")

    def test_rejects_workspace_outside_thread_home(self) -> None:
        outside = self.root / "outside-workspace"
        outside.mkdir()
        command = self._command()
        workspace_index = command.index("--workspace") + 1
        command[workspace_index] = str(outside)

        env = os.environ.copy()
        env["HOME"] = str(self.user_home)
        result = subprocess.run(command, capture_output=True, text=True, check=False, env=env)

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Workspace must be inside THREAD home", result.stderr)


if __name__ == "__main__":
    unittest.main()

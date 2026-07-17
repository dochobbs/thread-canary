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

        self.bridge = (
            self.agent_root
            / "agent"
            / "transports"
            / "hermes_tools_mcp_server.py"
        )
        self.bridge.parent.mkdir(parents=True)
        self.bridge_original = """from __future__ import annotations

import os
import sys
from typing import Any


TOOLS_WE_EXPOSE = [
    "text_to_speech",
]


# Tools we expose through the MCP bridge.
def build_server():
    # Discover Hermes tools so dispatch works.
    def _make_handler(tool_name: str):
        description = tool_name
        schema = {}

        def decorate():
            async def _dispatch(**kwargs):
                return kwargs
            _dispatch.__doc__ = description
            return _dispatch

        return decorate()

    for name in TOOLS_WE_EXPOSE:
        params_schema = {}
        _make_handler(name)
        handler = _make_handler(name)
"""
        self.bridge.write_text(self.bridge_original)

        self.fake_pythonpath = self.root / "fake-pythonpath"
        fake_hermes = self.fake_pythonpath / "hermes_cli"
        fake_hermes.mkdir(parents=True)
        (fake_hermes / "__init__.py").write_text("")
        (fake_hermes / "codex_runtime_plugin_migration.py").write_text(
            """import os
from types import SimpleNamespace


def migrate(*args, **kwargs):
    if os.environ.get("FAKE_MIGRATE_FAIL") == "1":
        raise RuntimeError("fake migration failure")
    return SimpleNamespace(target_path="fake-codex-config.toml")
"""
        )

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

    def _run(
        self,
        *extra: str,
        env_overrides: dict[str, str] | None = None,
    ) -> subprocess.CompletedProcess[str]:
        env = os.environ.copy()
        env["HOME"] = str(self.user_home)
        existing_pythonpath = env.get("PYTHONPATH")
        env["PYTHONPATH"] = str(self.fake_pythonpath)
        if existing_pythonpath:
            env["PYTHONPATH"] += os.pathsep + existing_pythonpath
        if env_overrides:
            env.update(env_overrides)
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

    def test_apply_refuses_existing_soul_without_force(self) -> None:
        soul = self.thread / "SOUL.md"
        soul.write_text("custom thread soul\n")

        result = self._run("--apply")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(str(soul.resolve()), result.stdout)
        self.assertIn("rerun with --force", result.stderr)
        self.assertEqual(soul.read_text(), "custom thread soul\n")

    def test_auth_copy_refuses_existing_target_without_force(self) -> None:
        target_auth = self.thread / "auth.json"
        target_auth.write_text('{"target": "auth"}\n')

        result = self._run("--apply", "--copy-auth")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn(str(target_auth.resolve()), result.stdout)
        self.assertIn("rerun with --force", result.stderr)
        self.assertEqual(target_auth.read_text(), '{"target": "auth"}\n')

    def test_apply_refuses_symlinked_thread_write_target_even_with_force(self) -> None:
        external_soul = self.root / "external-soul.md"
        external_soul.write_text("outside thread\n")
        soul = self.thread / "SOUL.md"
        soul.symlink_to(external_soul)

        result = self._run("--apply", "--force")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing symlinked THREAD write targets", result.stderr)
        self.assertEqual(external_soul.read_text(), "outside thread\n")

    def test_apply_refuses_symlinked_launch_agent_even_with_force(self) -> None:
        external_plist = self.root / "external-launch-agent.plist"
        external_plist.write_text("outside thread\n")
        self.launch_agent.parent.mkdir(parents=True)
        self.launch_agent.symlink_to(external_plist)

        result = self._run("--apply", "--force")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing symlinked THREAD write targets", result.stderr)
        self.assertIn(str(self.launch_agent), result.stderr)
        self.assertEqual(external_plist.read_text(), "outside thread\n")

    def test_sensitive_plugin_files_fail_closed_before_apply(self) -> None:
        plugin = self.source / "plugins" / "inkbox"
        for relative in [
            ".env.local",
            "credentials.json",
            "credentials.toml",
            "credentials/data.txt",
            "access.token",
            "identity.p12",
            "cache.sqlite",
            "runtime.state",
            "refresh-token.txt",
            "tokens/cache.bin",
        ]:
            target = plugin / relative
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text("not-a-real-secret\n")

        result = self._run("--apply")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing sensitive source plugin files", result.stderr)
        for relative in [
            ".env.local",
            "credentials.json",
            "credentials.toml",
            "credentials/data.txt",
            "access.token",
            "identity.p12",
            "cache.sqlite",
            "runtime.state",
            "refresh-token.txt",
            "tokens/cache.bin",
        ]:
            self.assertIn(relative, result.stderr)
        self.assertFalse((self.thread / "config.yaml").exists())

    def test_additional_plugin_file_requires_explicit_opt_in(self) -> None:
        helper = self.source / "plugins" / "inkbox" / "helpers.py"
        helper.write_text("VALUE = 1\n")

        refused = self._run("--apply")

        self.assertNotEqual(refused.returncode, 0)
        self.assertIn("--copy-source-plugin-file", refused.stderr)
        self.assertFalse((self.thread / "plugins" / "inkbox" / "helpers.py").exists())

        allowed = self._run(
            "--apply",
            "--copy-source-plugin-file",
            "helpers.py",
        )

        self.assertEqual(allowed.returncode, 0, allowed.stderr)
        self.assertEqual(
            (self.thread / "plugins" / "inkbox" / "helpers.py").read_text(),
            "VALUE = 1\n",
        )

    def test_inline_config_secret_is_rejected_before_apply(self) -> None:
        config = self.source / "config.yaml"
        config.write_text(
            config.read_text()
            + "providers:\n  - openai_api_key: not-a-real-secret\n"
        )

        result = self._run("--apply")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing literal secrets in source config.yaml", result.stderr)
        self.assertIn("openai_api_key", result.stderr)
        self.assertNotIn("not-a-real-secret", result.stderr)
        self.assertFalse((self.thread / "config.yaml").exists())

    def test_flow_mapping_config_secret_is_rejected_before_apply(self) -> None:
        config = self.source / "config.yaml"
        config.write_text(
            config.read_text()
            + "settings: {openai_api_key: not-a-real-secret}\n"
        )

        result = self._run("--apply")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("Refusing literal secrets in source config.yaml", result.stderr)
        self.assertIn("openai_api_key", result.stderr)
        self.assertNotIn("not-a-real-secret", result.stderr)
        self.assertFalse((self.thread / "config.yaml").exists())

    def test_environment_referenced_config_secret_is_allowed(self) -> None:
        config = self.source / "config.yaml"
        config.write_text(
            config.read_text()
            + "api_key: ${OPENAI_API_KEY} # loaded from the target environment\n"
        )

        result = self._run("--apply")

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn(
            "api_key: ${OPENAI_API_KEY} # loaded from the target environment",
            (self.thread / "config.yaml").read_text(),
        )

    def test_codex_bridge_patch_is_plan_only_until_apply_and_keeps_backup(self) -> None:
        planned = self._run("--patch-codex-bridge")

        self.assertEqual(planned.returncode, 0, planned.stderr)
        self.assertEqual(self.bridge.read_text(), self.bridge_original)

        applied = self._run("--apply", "--patch-codex-bridge")

        self.assertEqual(applied.returncode, 0, applied.stderr)
        patched = self.bridge.read_text()
        self.assertIn('"spotify_search"', patched)
        self.assertIn("def _signature_from_json_schema", patched)
        self.assertEqual(patched.count("_make_handler(name, params_schema)"), 2)
        self.assertNotIn("_make_handler(name)\n", patched)
        backup = self.bridge.with_name(
            f"{self.bridge.name}.before-thread-spotify.bak"
        )
        self.assertEqual(backup.read_text(), self.bridge_original)
        self.assertIn("codex_bridge_backup=", applied.stdout)
        self.assertIn("codex_mcp_migration=fake-codex-config.toml", applied.stdout)

    def test_codex_bridge_validation_failure_leaves_live_file_untouched(self) -> None:
        invalid_original = "# unsupported bridge layout\n"
        self.bridge.write_text(invalid_original)

        result = self._run("--apply", "--patch-codex-bridge")

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("bridge anchor", result.stderr)
        self.assertEqual(self.bridge.read_text(), invalid_original)
        self.assertFalse((self.thread / "config.yaml").exists())
        self.assertFalse(
            self.bridge.with_name(
                f"{self.bridge.name}.before-thread-spotify.bak"
            ).exists()
        )

    def test_codex_bridge_migration_failure_rolls_back_live_file(self) -> None:
        result = self._run(
            "--apply",
            "--patch-codex-bridge",
            env_overrides={"FAKE_MIGRATE_FAIL": "1"},
        )

        self.assertNotEqual(result.returncode, 0)
        self.assertIn("fake migration failure", result.stderr)
        self.assertEqual(self.bridge.read_text(), self.bridge_original)
        backup = self.bridge.with_name(
            f"{self.bridge.name}.before-thread-spotify.bak"
        )
        self.assertEqual(backup.read_text(), self.bridge_original)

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

#!/usr/bin/env python3
"""Stage a separate THREAD Hermes home from an existing Hermes layout.

Run on m3ultra after copying this repository to:

    ~/hermes-thread/workspace/thread-canary

The script is plan-only unless ``--apply`` is supplied. Credential and global
Codex bridge migration are separate, explicit opt-ins.
"""

from __future__ import annotations

import argparse
import os
import py_compile
import re
import secrets
import shutil
from pathlib import Path


def parse_env(path: Path) -> dict[str, str]:
    data: dict[str, str] = {}
    if not path.exists():
        return data
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        data[key] = value
    return data


def ensure_codex_spotify_bridge(agent_root: Path) -> None:
    """Expose Hermes Spotify tools to Codex app-server via hermes-tools MCP."""

    bridge = agent_root / "agent" / "transports" / "hermes_tools_mcp_server.py"
    if not bridge.exists():
        print(f"codex_bridge=missing:{bridge}")
        return

    text = bridge.read_text()
    if "from pathlib import Path" not in text:
        text = text.replace("import sys\nfrom typing", "import sys\nfrom pathlib import Path\nfrom typing")
    if "from inspect import Parameter, Signature" not in text:
        text = text.replace("import sys\n", "import sys\nfrom inspect import Parameter, Signature\n")

    infer_helper = '''\

def _infer_hermes_home_from_cwd() -> None:
    """Set HERMES_HOME from cwd when Codex launches MCP with a minimal env."""
    if os.environ.get("HERMES_HOME"):
        return
    try:
        cwd = Path.cwd().resolve()
    except Exception:
        return
    for candidate in (cwd, *cwd.parents):
        if (candidate / "config.yaml").exists() and (candidate / "auth.json").exists():
            os.environ["HERMES_HOME"] = str(candidate)
            return
'''
    if "def _infer_hermes_home_from_cwd" not in text:
        text = text.replace("\n\n# Tools we expose", infer_helper + "\n\n# Tools we expose")

    helper = '''\

def _annotation_from_json_schema(schema: Any) -> Any:
    if not isinstance(schema, dict):
        return Any
    schema_type = schema.get("type")
    if isinstance(schema_type, list):
        schema_type = next((item for item in schema_type if item != "null"), None)
    if schema_type == "string":
        return str
    if schema_type == "integer":
        return int
    if schema_type == "number":
        return float
    if schema_type == "boolean":
        return bool
    if schema_type == "array":
        return list
    if schema_type == "object":
        return dict
    return Any


def _signature_from_json_schema(schema: Any) -> Signature | None:
    if not isinstance(schema, dict):
        return None
    properties = schema.get("properties") or {}
    if not isinstance(properties, dict):
        return None
    required = set(schema.get("required") or [])
    parameters = []
    for raw_name, prop_schema in properties.items():
        name = str(raw_name)
        if not name.isidentifier():
            continue
        default = Parameter.empty if name in required else None
        parameters.append(Parameter(
            name,
            Parameter.KEYWORD_ONLY,
            default=default,
            annotation=_annotation_from_json_schema(prop_schema),
        ))
    return Signature(parameters)
'''
    if "_signature_from_json_schema" not in text:
        text = text.replace("\n\n# Tools we expose", helper + "\n\n# Tools we expose")

    if '"spotify_search"' not in text:
        text = text.replace(
            '    "text_to_speech",\n',
            '    "text_to_speech",\n'
            '    "spotify_playback",\n'
            '    "spotify_devices",\n'
            '    "spotify_queue",\n'
            '    "spotify_search",\n'
            '    "spotify_playlists",\n'
            '    "spotify_albums",\n'
            '    "spotify_library",\n',
        )

    if "    _infer_hermes_home_from_cwd()\n\n    # Discover" not in text:
        text = text.replace(
            "    # Discover Hermes tools so dispatch works.\n",
            "    _infer_hermes_home_from_cwd()\n\n"
            "    # Discover Hermes tools so dispatch works.\n",
        )

    if "from hermes_cli.plugins import discover_plugins" not in text:
        text = text.replace(
            "    # Discover Hermes tools so dispatch works.\n",
            "    # Discover plugin tools before asking model_tools for definitions.\n"
            "    try:\n"
            "        from hermes_cli.plugins import discover_plugins\n"
            "        discover_plugins()\n"
            "    except Exception:\n"
            "        logger.debug(\"plugin discovery failed while building hermes-tools MCP server\", exc_info=True)\n\n"
            "    # Discover Hermes tools so dispatch works.\n",
        )

    text = text.replace(
        "def _make_handler(tool_name: str):",
        "def _make_handler(tool_name: str, schema: dict):",
    )
    text = text.replace(
        "_dispatch.__doc__ = description\n            return _dispatch",
        "_dispatch.__doc__ = description\n"
        "            signature = _signature_from_json_schema(schema)\n"
        "            if signature is not None:\n"
        "                _dispatch.__signature__ = signature\n"
        "            return _dispatch",
    )
    text = text.replace("_make_handler(name)", "_make_handler(name, params_schema)")

    bridge.write_text(text)
    py_compile.compile(str(bridge), doraise=True)

    try:
        from hermes_cli.codex_runtime_plugin_migration import migrate
    except Exception as exc:
        print(f"codex_mcp_migration=skipped:{exc}")
        return

    old_home = os.environ.pop("HERMES_HOME", None)
    try:
        report = migrate({}, discover_plugins=False, default_permission_profile=None)
    finally:
        if old_home is not None:
            os.environ["HERMES_HOME"] = old_home
    print(f"codex_mcp_migration={report.target_path}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Stage an isolated THREAD Hermes runtime from a source Hermes home.",
    )
    parser.add_argument(
        "--source-home",
        type=Path,
        default=Path("~/hermes-ozy"),
        help="Hermes home used as the configuration and Inkbox plugin source.",
    )
    parser.add_argument(
        "--thread-home",
        type=Path,
        default=Path("~/hermes-thread"),
        help="Destination Hermes home for THREAD.",
    )
    parser.add_argument(
        "--workspace",
        type=Path,
        help="Copied thread-canary checkout (defaults under THREAD home).",
    )
    parser.add_argument(
        "--agent-root",
        type=Path,
        default=Path("~/.hermes/hermes-agent"),
        help="Installed Hermes agent root used by launchd and optional bridge patching.",
    )
    parser.add_argument(
        "--launch-agent-path",
        type=Path,
        default=Path("~/Library/LaunchAgents/ai.hermes.thread.gateway.plist"),
        help="Destination launchd plist path.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Apply the displayed plan. Without this flag, no files are changed.",
    )
    parser.add_argument(
        "--copy-auth",
        action="store_true",
        help="Explicitly copy auth.json from the source Hermes home.",
    )
    parser.add_argument(
        "--copy-source-env-key",
        action="append",
        default=[],
        metavar="KEY",
        help="Copy one named source .env key when absent in the THREAD .env; repeat as needed.",
    )
    parser.add_argument(
        "--patch-codex-bridge",
        action="store_true",
        help="Explicitly patch the installed Hermes Codex bridge and global MCP config.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Allow replacement of the generated config, Inkbox plugin, and launchd plist.",
    )
    return parser


def main() -> None:
    args = build_parser().parse_args()
    home = Path.home()
    ozy = args.source_home.expanduser().resolve()
    thread = args.thread_home.expanduser().resolve()
    workspace = (
        args.workspace.expanduser().resolve()
        if args.workspace
        else thread / "workspace" / "thread-canary"
    )
    agent_root = args.agent_root.expanduser().resolve()
    launch_agent = args.launch_agent_path.expanduser().resolve()

    if ozy == thread:
        raise SystemExit("Source and THREAD Hermes homes must be different")
    if thread in {Path("/"), home.resolve()}:
        raise SystemExit(f"Refusing unsafe THREAD home: {thread}")
    try:
        workspace.relative_to(thread)
    except ValueError as exc:
        raise SystemExit(f"Workspace must be inside THREAD home: {thread}") from exc

    if not workspace.exists():
        raise SystemExit(f"Missing copied workspace: {workspace}")
    if not (ozy / "config.yaml").exists():
        raise SystemExit(f"Missing source Hermes config: {ozy / 'config.yaml'}")
    if not (ozy / "plugins" / "inkbox").is_dir():
        raise SystemExit(f"Missing source Inkbox plugin: {ozy / 'plugins' / 'inkbox'}")
    for required_plugin_file in [
        ozy / "plugins" / "inkbox" / "adapter.py",
        ozy / "plugins" / "inkbox" / "plugin.yaml",
    ]:
        if not required_plugin_file.is_file():
            raise SystemExit(f"Missing required Inkbox plugin file: {required_plugin_file}")
    for required in [
        workspace / ".hermes.md",
        workspace / "AGENTS.md",
        workspace / "docs" / "demo" / "THREAD_DOSSIER_INDEX.md",
        workspace / "docs" / "prompts" / "thread-agent-tone.md",
    ]:
        if not required.exists():
            raise SystemExit(f"Missing required Thread context file: {required}")

    copy_source_env_keys = sorted(set(args.copy_source_env_key))
    for key in copy_source_env_keys:
        if not re.fullmatch(r"[A-Z][A-Z0-9_]*", key):
            raise SystemExit(f"Invalid source .env key name: {key}")
    if "INKBOX_API_KEY" in copy_source_env_keys:
        raise SystemExit("Provision the THREAD-specific INKBOX_API_KEY directly in the target .env")
    source_env = parse_env(ozy / ".env") if copy_source_env_keys else {}
    for key in copy_source_env_keys:
        if key not in source_env:
            raise SystemExit(f"Requested source .env key is missing: {key}")

    auth_src = ozy / "auth.json"
    if args.copy_auth and not auth_src.is_file():
        raise SystemExit(f"Requested auth copy but source is missing: {auth_src}")
    bridge = agent_root / "agent" / "transports" / "hermes_tools_mcp_server.py"
    if args.patch_codex_bridge and not bridge.is_file():
        raise SystemExit(f"Requested Codex bridge patch but source is missing: {bridge}")
    launch_python = agent_root / "venv" / "bin" / "python"
    if not launch_python.is_file():
        raise SystemExit(f"Missing Hermes runtime Python: {launch_python}")

    config_text = (ozy / "config.yaml").read_text()
    config_text = config_text.replace(str(ozy), str(thread))
    config_text = config_text.replace("toolsets:\n- hermes-cli", "toolsets:\n- hermes-cli\n- spotify")
    cwd_pattern = r"(?m)^([ \t]*)cwd:[^\n]*$"
    if len(re.findall(cwd_pattern, config_text)) != 1:
        raise SystemExit("Expected exactly one cwd setting in source config")
    config_text = re.sub(cwd_pattern, rf"\1cwd: {workspace}", config_text, count=1)
    config_text = re.sub(r"file_read_max_chars: \d+", "file_read_max_chars: 300000", config_text)
    config_text = re.sub(r"memory_char_limit: \d+", "memory_char_limit: 12000", config_text)
    config_text = re.sub(r"user_char_limit: \d+", "user_char_limit: 6000", config_text)
    config_text = config_text.replace(
        "plugins:\n  enabled:\n  - inkbox-imessage\n  disabled: []",
        "plugins:\n  enabled:\n  - inkbox-imessage\n  - spotify\n  disabled: []",
    )
    for expected in [str(workspace), "inkbox-imessage", "spotify"]:
        if expected not in config_text:
            raise SystemExit(f"Transformed config is missing expected value: {expected}")

    print(f"mode={'apply' if args.apply else 'plan_only'}")
    print(f"source_home={ozy}")
    print(f"thread_home={thread}")
    print(f"workspace={workspace}")
    print(f"agent_root={agent_root}")
    print(f"launch_agent={launch_agent}")
    print(f"copy_auth={args.copy_auth}")
    print("copy_source_env_keys=" + ",".join(copy_source_env_keys))
    print(f"patch_codex_bridge={args.patch_codex_bridge}")
    replace_targets = [
        thread / "config.yaml",
        thread / "plugins" / "inkbox",
        launch_agent,
    ]
    existing_replace_targets = [path for path in replace_targets if path.exists()]
    if existing_replace_targets:
        print("existing_replace_targets=" + ",".join(map(str, existing_replace_targets)))
    if not args.apply:
        return
    if existing_replace_targets and not args.force:
        raise SystemExit("Generated targets already exist; inspect the plan and rerun with --force")
    for path in [
        thread,
        thread / "logs",
        thread / "plugins",
        thread / "memories",
        thread / "docs",
        thread / "sessions",
        thread / "cron",
    ]:
        path.mkdir(parents=True, exist_ok=True)

    (thread / "config.yaml").write_text(config_text)

    if args.copy_auth:
        shutil.copy2(auth_src, thread / "auth.json")

    plugin_src = ozy / "plugins" / "inkbox"
    plugin_dst = thread / "plugins" / "inkbox"
    if plugin_dst.exists():
        shutil.rmtree(plugin_dst)
    shutil.copytree(
        plugin_src,
        plugin_dst,
        ignore=shutil.ignore_patterns(
            "__pycache__",
            "*.pyc",
            ".env",
            "auth.json",
            "*.key",
            "*.pem",
        ),
    )

    adapter = plugin_dst / "adapter.py"
    adapter_text = adapter.read_text()
    adapter_text = adapter_text.replace(
        "Identity handle owning the line (e.g. ozy)",
        "Identity handle owning the line (e.g. thread)",
    )
    adapter_text = adapter_text.replace(
        "Idempotently register the inbound webhook subscription for ozy.",
        "Idempotently register the inbound webhook subscription for the configured identity.",
    )
    adapter_text = adapter_text.replace(
        "'connect @ozy' to the inkbox triage line",
        "'connect @thread' to the inkbox triage line",
    )
    adapter.write_text(adapter_text)

    plugin_yaml = plugin_dst / "plugin.yaml"
    plugin_yaml.write_text(plugin_yaml.read_text().replace("(e.g. ozy)", "(e.g. thread)"))

    launch_agent.parent.mkdir(parents=True, exist_ok=True)
    venv = agent_root / "venv"
    launch_path = str(venv / "bin" / "python")
    launch_env_path = ":".join(
        [
            str(venv / "bin"),
            str(agent_root / "node_modules" / ".bin"),
            "/opt/homebrew/bin",
            "/opt/homebrew/sbin",
            str(home / ".local" / "bin"),
            "/usr/local/bin",
            "/usr/bin",
            "/bin",
            "/usr/sbin",
            "/sbin",
        ]
    )
    launch_agent.write_text(
        f"""<?xml version=\"1.0\" encoding=\"UTF-8\"?>
<!DOCTYPE plist PUBLIC \"-//Apple//DTD PLIST 1.0//EN\" \"http://www.apple.com/DTDs/PropertyList-1.0.dtd\">
<plist version=\"1.0\">
<dict>
    <key>Label</key>
    <string>ai.hermes.thread.gateway</string>

    <key>ProgramArguments</key>
    <array>
        <string>{launch_path}</string>
        <string>-m</string>
        <string>hermes_cli.main</string>
        <string>gateway</string>
        <string>run</string>
        <string>--replace</string>
    </array>

    <key>WorkingDirectory</key>
    <string>{workspace}</string>

    <key>EnvironmentVariables</key>
    <dict>
        <key>PATH</key>
        <string>{launch_env_path}</string>
        <key>VIRTUAL_ENV</key>
        <string>{venv}</string>
        <key>HERMES_HOME</key>
        <string>{thread}</string>
    </dict>

    <key>RunAtLoad</key>
    <true/>

    <key>KeepAlive</key>
    <dict>
        <key>SuccessfulExit</key>
        <false/>
    </dict>

    <key>StandardOutPath</key>
    <string>{thread}/logs/gateway.log</string>

    <key>StandardErrorPath</key>
    <string>{thread}/logs/gateway.error.log</string>
</dict>
</plist>
"""
    )

    existing_thread_env = parse_env(thread / ".env")
    thread_env = dict(existing_thread_env)
    thread_env.setdefault("HERMES_GATEWAY_TOKEN", secrets.token_urlsafe(32))
    thread_env["INKBOX_AGENT_HANDLE"] = "thread"
    thread_env["INKBOX_WEBHOOK_PORT"] = "8788"
    thread_env["PATH"] = "/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin"
    for key in copy_source_env_keys:
        thread_env.setdefault(key, source_env[key])
    thread_env.setdefault("INKBOX_ALLOW_ALL_USERS", "false")
    env_path = thread / ".env"
    env_path.write_text("\n".join(f"{key}={value}" for key, value in thread_env.items()) + "\n")
    os.chmod(env_path, 0o600)

    hermes_context = (workspace / ".hermes.md").read_text()
    tone = (workspace / "docs" / "prompts" / "thread-agent-tone.md").read_text()
    soul = (
        "# THREAD Soul\n\n"
        "You are THREAD, a private operating agent for a college student. "
        "Your home corpus is the copied `thread-canary` workspace. Keep the "
        "student in control of sharing, use the dossier before answering "
        "specific demo questions, and quietly maintain the health-continuity "
        "layer without turning yourself into a clinician.\n\n"
        "## Hermes Context\n\n"
        f"{hermes_context}\n\n"
        "## Voice Source\n\n"
        f"{tone}"
    )
    (thread / "SOUL.md").write_text(soul)

    if args.patch_codex_bridge:
        ensure_codex_spotify_bridge(agent_root)
    else:
        print("codex_bridge=skipped:not_requested")

    print(f"thread_home={thread}")
    print(f"workspace={workspace}")
    print(f"config={thread / 'config.yaml'}")
    print(f"plugin={plugin_dst}")
    print(f"launch_agent={launch_agent}")
    print(f"agents={workspace / 'AGENTS.md'}")
    print("env_keys=" + ",".join(sorted(thread_env)))


if __name__ == "__main__":
    main()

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
import re
import secrets
import shutil
from pathlib import Path
from typing import Any, Callable


DEFAULT_PLUGIN_FILES = {
    Path("adapter.py"),
    Path("plugin.yaml"),
}

SENSITIVE_PLUGIN_NAMES = {
    ".env",
    ".token",
    "auth.json",
    "credential",
    "credential.json",
    "credentials",
    "credentials.json",
    "secret",
    "secret.json",
    "secrets",
    "secrets.json",
    "state",
    "state.json",
    "token",
    "token.json",
    "tokens",
}

SENSITIVE_PLUGIN_SUFFIXES = {
    ".db",
    ".env",
    ".key",
    ".p12",
    ".pem",
    ".pfx",
    ".sqlite",
    ".sqlite3",
    ".state",
    ".token",
}

SENSITIVE_PLUGIN_DATA_SUFFIXES = {
    "",
    ".conf",
    ".config",
    ".json",
    ".toml",
    ".txt",
    ".yaml",
    ".yml",
}

SENSITIVE_CONFIG_KEY = re.compile(
    r"^(?:[a-z0-9]+[_-])*(?:api[_-]?key|access[_-]?token|auth[_-]?token|client[_-]?secret|"
    r"credential(?:s)?|gateway[_-]?token|password|private[_-]?key|"
    r"refresh[_-]?token|secret|token)$",
    re.IGNORECASE,
)

YAML_KEY_ASSIGNMENT = re.compile(
    r"(?=(?<![A-Za-z0-9_-])['\"]?(?P<key>[A-Za-z0-9_-]+)['\"]?\s*:"
    r"\s*(?P<value>['\"]?\$\{[^}\n]+\}['\"]?|[^,}\]\n]*))"
)

SAFE_CONFIG_SECRET_VALUES = {
    "",
    "''",
    '""',
    "false",
    "null",
    "none",
    "true",
    "~",
}


def find_inline_config_secret_keys(text: str) -> list[str]:
    """Return sensitive YAML keys whose values are literals, not env references."""

    findings: set[str] = set()
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        scan_line = line.split(" #", 1)[0]
        for match in YAML_KEY_ASSIGNMENT.finditer(scan_line):
            normalized_key = match.group("key")
            if not SENSITIVE_CONFIG_KEY.fullmatch(normalized_key):
                continue
            normalized_value = match.group("value").strip()
            if normalized_value.casefold() in SAFE_CONFIG_SECRET_VALUES:
                continue
            unquoted_value = normalized_value.strip("'\"")
            if re.fullmatch(r"\$\{[A-Z][A-Z0-9_]*\}", unquoted_value):
                continue
            if re.fullmatch(r"\$[A-Z][A-Z0-9_]*", unquoted_value):
                continue
            if re.fullmatch(r"!env\s+[A-Z][A-Z0-9_]*", unquoted_value):
                continue
            if re.fullmatch(r"env:[A-Z][A-Z0-9_]*", unquoted_value):
                continue
            findings.add(normalized_key)
    return sorted(findings)


def is_sensitive_plugin_path(path: Path) -> bool:
    """Return whether a source plugin path looks like runtime credential state."""

    for part in path.parts:
        component = Path(part)
        name = component.name.casefold()
        stem = component.stem.casefold()
        data_like_sensitive_name = (
            any(
                marker in stem
                for marker in ("credential", "secret", "token", "state")
            )
            and component.suffix.casefold() in SENSITIVE_PLUGIN_DATA_SUFFIXES
        )
        if (
            name in SENSITIVE_PLUGIN_NAMES
            or name.startswith(".env.")
            or component.suffix.casefold() in SENSITIVE_PLUGIN_SUFFIXES
            or data_like_sensitive_name
        ):
            return True
    return False


def normalize_plugin_relative_path(raw: str) -> Path:
    """Validate a user-selected source plugin file path."""

    path = Path(raw)
    unsafe_parts = any(part in {"", ".", ".."} for part in path.parts)
    if path.is_absolute() or not path.parts or unsafe_parts:
        raise SystemExit(f"Invalid source plugin file path: {raw}")
    return path


def inventory_source_plugin(plugin_src: Path) -> tuple[set[Path], set[Path], set[Path]]:
    """Return regular, generated, and sensitive paths under a source plugin."""

    regular: set[Path] = set()
    generated: set[Path] = set()
    sensitive: set[Path] = set()
    for path in plugin_src.rglob("*"):
        relative = path.relative_to(plugin_src)
        if path.is_symlink():
            raise SystemExit(f"Refusing symlink in source plugin: {relative}")
        if path.is_dir():
            continue
        if "__pycache__" in relative.parts or path.suffix.casefold() == ".pyc":
            generated.add(relative)
        elif is_sensitive_plugin_path(relative):
            sensitive.add(relative)
        else:
            regular.add(relative)
    return regular, generated, sensitive


def replace_exactly_once(text: str, old: str, new: str, label: str) -> str:
    """Apply a required bridge transform without silently accepting drift."""

    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"Expected exactly one {label} bridge anchor; found {count}")
    return text.replace(old, new, 1)


def replace_one_or_more(text: str, old: str, new: str, label: str) -> str:
    """Apply a required transform to every supported occurrence."""

    count = text.count(old)
    if count < 1:
        raise RuntimeError(f"Expected at least one {label} bridge anchor; found 0")
    return text.replace(old, new)


def build_codex_spotify_bridge_candidate(original: str, bridge: Path) -> str:
    """Build and validate a complete bridge patch without touching the live file."""

    text = original
    if "from pathlib import Path" not in text:
        text = replace_exactly_once(
            text,
            "import sys\nfrom typing",
            "import sys\nfrom pathlib import Path\nfrom typing",
            "pathlib import",
        )
    if "from inspect import Parameter, Signature" not in text:
        text = replace_exactly_once(
            text,
            "import sys\n",
            "import sys\nfrom inspect import Parameter, Signature\n",
            "inspect import",
        )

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
        text = replace_exactly_once(
            text,
            "\n\n# Tools we expose",
            infer_helper + "\n\n# Tools we expose",
            "tools section for Hermes-home helper",
        )

    signature_helper = '''\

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
    if "def _signature_from_json_schema" not in text:
        text = replace_exactly_once(
            text,
            "\n\n# Tools we expose",
            signature_helper + "\n\n# Tools we expose",
            "tools section for signature helper",
        )

    if '"spotify_search"' not in text:
        text = replace_exactly_once(
            text,
            '    "text_to_speech",\n',
            '    "text_to_speech",\n'
            '    "spotify_playback",\n'
            '    "spotify_devices",\n'
            '    "spotify_queue",\n'
            '    "spotify_search",\n'
            '    "spotify_playlists",\n'
            '    "spotify_albums",\n'
            '    "spotify_library",\n',
            "text-to-speech tool",
        )

    if "    _infer_hermes_home_from_cwd()\n\n    # Discover" not in text:
        text = replace_exactly_once(
            text,
            "    # Discover Hermes tools so dispatch works.\n",
            "    _infer_hermes_home_from_cwd()\n\n"
            "    # Discover Hermes tools so dispatch works.\n",
            "tool discovery",
        )

    if "from hermes_cli.plugins import discover_plugins" not in text:
        text = replace_exactly_once(
            text,
            "    # Discover Hermes tools so dispatch works.\n",
            "    # Discover plugin tools before asking model_tools for definitions.\n"
            "    try:\n"
            "        from hermes_cli.plugins import discover_plugins\n"
            "        discover_plugins()\n"
            "    except Exception:\n"
            "        logger.debug(\"plugin discovery failed while building hermes-tools MCP server\", exc_info=True)\n\n"
            "    # Discover Hermes tools so dispatch works.\n",
            "plugin discovery",
        )

    if "def _make_handler(tool_name: str, schema: dict):" not in text:
        text = replace_exactly_once(
            text,
            "def _make_handler(tool_name: str):",
            "def _make_handler(tool_name: str, schema: dict):",
            "handler signature",
        )
    if "_dispatch.__signature__ = signature" not in text:
        text = replace_exactly_once(
            text,
            "_dispatch.__doc__ = description\n            return _dispatch",
            "_dispatch.__doc__ = description\n"
            "            signature = _signature_from_json_schema(schema)\n"
            "            if signature is not None:\n"
            "                _dispatch.__signature__ = signature\n"
            "            return _dispatch",
            "handler return",
        )
    if "_make_handler(name, params_schema)" not in text:
        text = replace_one_or_more(
            text,
            "_make_handler(name)",
            "_make_handler(name, params_schema)",
            "handler registration",
        )

    required_markers = [
        "from pathlib import Path",
        "from inspect import Parameter, Signature",
        "def _infer_hermes_home_from_cwd",
        "def _annotation_from_json_schema",
        "def _signature_from_json_schema",
        '"spotify_playback"',
        '"spotify_devices"',
        '"spotify_queue"',
        '"spotify_search"',
        '"spotify_playlists"',
        '"spotify_albums"',
        '"spotify_library"',
        "_infer_hermes_home_from_cwd()",
        "from hermes_cli.plugins import discover_plugins",
        "def _make_handler(tool_name: str, schema: dict):",
        "_dispatch.__signature__ = signature",
        "_make_handler(name, params_schema)",
    ]
    missing = [marker for marker in required_markers if marker not in text]
    if missing:
        raise RuntimeError("Bridge candidate is missing required transforms: " + ", ".join(missing))
    compile(text, str(bridge), "exec")
    return text


def copy_file_atomically(source: Path, destination: Path) -> None:
    """Copy a file into place atomically while preserving source metadata."""

    temporary = destination.with_name(
        f".{destination.name}.{secrets.token_hex(8)}.tmp"
    )
    try:
        shutil.copy2(source, temporary)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


def write_text_atomically(destination: Path, text: str, mode: int) -> None:
    """Write validated text next to its destination and atomically replace it."""

    temporary = destination.with_name(
        f".{destination.name}.{secrets.token_hex(8)}.tmp"
    )
    try:
        with temporary.open("x") as handle:
            handle.write(text)
            handle.flush()
            os.fsync(handle.fileno())
        os.chmod(temporary, mode)
        os.replace(temporary, destination)
    finally:
        temporary.unlink(missing_ok=True)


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


def load_codex_migrate() -> Callable[..., Any]:
    """Load the Codex MCP migration before any live bridge mutation."""

    try:
        from hermes_cli.codex_runtime_plugin_migration import migrate
    except Exception as exc:
        raise RuntimeError(
            "Codex MCP migration is unavailable; bridge was not modified"
        ) from exc
    return migrate


def ensure_codex_spotify_bridge(
    agent_root: Path,
    migrate_fn: Callable[..., Any] | None = None,
) -> None:
    """Atomically expose Hermes Spotify tools to Codex via hermes-tools MCP."""

    bridge = agent_root / "agent" / "transports" / "hermes_tools_mcp_server.py"
    if not bridge.is_file():
        raise RuntimeError(f"Missing Codex bridge: {bridge}")

    original = bridge.read_text()
    candidate = build_codex_spotify_bridge_candidate(original, bridge)

    if migrate_fn is None:
        migrate_fn = load_codex_migrate()

    backup: Path | None = None
    if candidate != original:
        backup = bridge.with_name(f"{bridge.name}.before-thread-spotify.bak")
        copy_file_atomically(bridge, backup)
        write_text_atomically(bridge, candidate, bridge.stat().st_mode & 0o777)

    old_home = os.environ.pop("HERMES_HOME", None)
    try:
        report = migrate_fn({}, discover_plugins=False, default_permission_profile=None)
        target_path = report.target_path
    except Exception:
        if backup is not None:
            copy_file_atomically(backup, bridge)
        raise
    finally:
        if old_home is None:
            os.environ.pop("HERMES_HOME", None)
        else:
            os.environ["HERMES_HOME"] = old_home

    if backup is not None:
        print(f"codex_bridge_backup={backup}")
    print(f"codex_mcp_migration={target_path}")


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
        "--copy-source-plugin-file",
        action="append",
        default=[],
        metavar="RELATIVE_PATH",
        help=(
            "Copy one additional non-sensitive source Inkbox plugin file; "
            "adapter.py and plugin.yaml are the only defaults. Repeat as needed."
        ),
    )
    parser.add_argument(
        "--patch-codex-bridge",
        action="store_true",
        help="Explicitly patch the installed Hermes Codex bridge and global MCP config.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help=(
            "Allow replacement of generated runtime files and an explicitly "
            "copied auth.json."
        ),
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
    launch_agent = args.launch_agent_path.expanduser().absolute()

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
    plugin_src = ozy / "plugins" / "inkbox"
    if not plugin_src.is_dir():
        raise SystemExit(f"Missing source Inkbox plugin: {plugin_src}")
    for required_plugin_file in [
        plugin_src / "adapter.py",
        plugin_src / "plugin.yaml",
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

    requested_plugin_files = {
        normalize_plugin_relative_path(raw)
        for raw in args.copy_source_plugin_file
    }
    regular_plugin_files, _generated_plugin_files, sensitive_plugin_files = (
        inventory_source_plugin(plugin_src)
    )
    if sensitive_plugin_files:
        raise SystemExit(
            "Refusing sensitive source plugin files; provision runtime credentials "
            "directly in THREAD instead: "
            + ",".join(map(str, sorted(sensitive_plugin_files)))
        )
    missing_requested_plugin_files = requested_plugin_files - regular_plugin_files
    if missing_requested_plugin_files:
        raise SystemExit(
            "Requested source plugin files are missing or not regular files: "
            + ",".join(map(str, sorted(missing_requested_plugin_files)))
        )
    unexpected_plugin_files = (
        regular_plugin_files - DEFAULT_PLUGIN_FILES - requested_plugin_files
    )
    if unexpected_plugin_files:
        raise SystemExit(
            "Additional source plugin files require explicit "
            "--copy-source-plugin-file opt-in: "
            + ",".join(map(str, sorted(unexpected_plugin_files)))
        )
    selected_plugin_files = DEFAULT_PLUGIN_FILES | requested_plugin_files

    auth_src = ozy / "auth.json"
    if args.copy_auth and not auth_src.is_file():
        raise SystemExit(f"Requested auth copy but source is missing: {auth_src}")
    bridge = agent_root / "agent" / "transports" / "hermes_tools_mcp_server.py"
    bridge_migrate_fn: Callable[..., Any] | None = None
    if args.patch_codex_bridge and not bridge.is_file():
        raise SystemExit(f"Requested Codex bridge patch but source is missing: {bridge}")
    if args.patch_codex_bridge:
        try:
            build_codex_spotify_bridge_candidate(bridge.read_text(), bridge)
            bridge_migrate_fn = load_codex_migrate()
        except Exception as exc:
            raise SystemExit(f"Codex bridge preflight failed: {exc}") from exc
    launch_python = agent_root / "venv" / "bin" / "python"
    if not launch_python.is_file():
        raise SystemExit(f"Missing Hermes runtime Python: {launch_python}")

    config_text = (ozy / "config.yaml").read_text()
    inline_config_secret_keys = find_inline_config_secret_keys(config_text)
    if inline_config_secret_keys:
        raise SystemExit(
            "Refusing literal secrets in source config.yaml; use environment "
            "references instead. Sensitive keys: "
            + ",".join(inline_config_secret_keys)
        )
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
    print(
        "copy_source_plugin_files="
        + ",".join(map(str, sorted(selected_plugin_files)))
    )
    print(f"patch_codex_bridge={args.patch_codex_bridge}")
    replace_targets = [
        thread / "config.yaml",
        thread / "plugins" / "inkbox",
        thread / "SOUL.md",
        launch_agent,
    ]
    if args.copy_auth:
        replace_targets.append(thread / "auth.json")
    symlink_targets = [
        path
        for path in [*replace_targets, thread / ".env", thread / "plugins"]
        if path.is_symlink()
    ]
    if symlink_targets:
        raise SystemExit(
            "Refusing symlinked THREAD write targets: "
            + ",".join(map(str, symlink_targets))
        )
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

    plugin_dst = thread / "plugins" / "inkbox"
    if plugin_dst.exists():
        shutil.rmtree(plugin_dst)
    plugin_dst.mkdir(parents=True)
    for relative in sorted(selected_plugin_files):
        destination = plugin_dst / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(plugin_src / relative, destination)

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
        try:
            ensure_codex_spotify_bridge(agent_root, migrate_fn=bridge_migrate_fn)
        except Exception as exc:
            raise SystemExit(f"Codex bridge patch failed: {exc}") from exc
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

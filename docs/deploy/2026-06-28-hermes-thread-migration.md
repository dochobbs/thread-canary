# 2026-06-28 Hermes THREAD Migration

## Goal

Stage THREAD as its own Hermes agent on `m3ultra` in `~/hermes-thread`, using
the same Inkbox/iMessage communications panel pattern as the existing Hermes
agent, while preserving the full demo dossier corpus as agent-readable context.

## Concept Boundary

THREAD is not only a memory tool. It is a college-student operating agent
template with onboarding, student-life state, action production, and a quiet
health-continuity layer.

The health layer should stay implicit in normal use. It remembers symptoms,
medications, allergies, records, appointments, sleep, food, stress, sports, and
care-plan continuity, then connects those signals to campus life. It must not
diagnose or present itself as a clinician.

## Source Corpus

The complete dossier corpus lives under `docs/demo/` and is indexed by
`docs/demo/THREAD_DOSSIER_INDEX.md`.

Expected migration behavior:

- copy this repository into `~/hermes-thread/workspace/thread-canary`
- set the Hermes terminal working directory to that copied repo
- set the Thread launchd `WorkingDirectory` to
  `~/hermes-thread/workspace/thread-canary` so iMessage turns load project
  `.hermes.md` context and resolve dossier paths relative to the repo
- stage `~/Library/LaunchAgents/ai.hermes.thread.gateway.plist` as a separate
  launchd service label
- include `.hermes.md` and `docs/demo/THREAD_DOSSIER_INDEX.md` in automatic
  context
- include `AGENTS.md` for the Codex app-server runtime; this is the instruction
  file Codex reads directly from the workspace, and it routes the model into
  `.hermes.md`, the dossier index, and Spotify behavior
- preserve all full dossier markdown and CSV files so the agent can open them
  on demand
- keep the canary build available for the visual demo

## Safe Setup Usage

The setup command is plan-only by default. Review its resolved paths and
replacement targets before allowing writes:

```sh
python3 scripts/setup-hermes-thread-remote.py \
  --source-home ~/hermes-ozy \
  --thread-home ~/hermes-thread
```

Apply the reviewed plan explicitly:

```sh
python3 scripts/setup-hermes-thread-remote.py \
  --source-home ~/hermes-ozy \
  --thread-home ~/hermes-thread \
  --apply
```

The command preserves an existing Thread `.env`, generates a gateway token
only when one is absent, and does not inherit source credentials by default.
Copying `auth.json`, named source `.env` keys, or patching the shared Codex
bridge each requires its own opt-in flag. Provision the Thread-specific
`INKBOX_API_KEY` directly in `~/hermes-thread/.env`; the setup command refuses
to inherit that identity-specific key from Ozy.

Only `adapter.py` and `plugin.yaml` are copied from the source Inkbox plugin by
default. Any additional non-sensitive support file must be named explicitly,
once per file:

```sh
python3 scripts/setup-hermes-thread-remote.py \
  --source-home ~/hermes-ozy \
  --thread-home ~/hermes-thread \
  --copy-source-plugin-file helpers.py
```

The preflight fails closed for source-plugin symlinks, credential/state file
patterns such as `.env.local`, `credentials.json`, token/key files, PKCS #12
files, SQLite stores, and state files. It also rejects literal secret values in
the source `config.yaml`; sensitive config keys must use environment references
such as `${OPENAI_API_KEY}`. Extra plugin files that are not sensitive still
require the explicit file opt-in above.

Existing generated config, plugin, `SOUL.md`, and launchd targets require
`--force` after the plan has shown what will be replaced. An existing target
`auth.json` is also protected by `--force` whenever `--copy-auth` is requested.
Symlinked THREAD write targets are refused even with `--force`.
The optional shared Codex bridge patch is built and syntax-checked before the
live bridge is touched, keeps a neighboring backup, replaces the bridge
atomically, and restores the backup if Codex MCP migration fails.

## Inkbox Status

Preflight showed the global `m3ultra` Inkbox key could see `ozy` but not
`thread`. A separate Thread Inkbox API key was installed into
`~/hermes-thread/.env`; do not copy it into this repository.

With that runtime key loaded, the Thread identity resolves as:

- handle: `thread`
- identity id: runtime-provisioned and intentionally omitted from the repository
- iMessage enabled: `true`
- tunnel host: configured in the private Thread runtime

The separate launchd service is staged at
`~/Library/LaunchAgents/ai.hermes.thread.gateway.plist` under label
`ai.hermes.thread.gateway`.

Latest live check (2026-07-01):

- `launchctl list` shows `ai.hermes.thread.gateway` running separately from
  `ai.hermes.gateway`
- Thread gateway log shows the private Inkbox tunnel connected to
  `http://127.0.0.1:8788`
- the private Thread webhook subscription was created successfully
- `HERMES_HOME="$HOME/hermes-thread" ... hermes_cli.main -z "Reply with exactly THREAD_HERMES_OK."`
  returned `THREAD_HERMES_OK`

## Verification Checklist

- local `npm test`: passed, 6 files / 51 tests
- local `npm run build`: passed
- remote `HERMES_HOME="$HOME/hermes-thread" ... auth status openai-codex`: logged in
- remote one-shot Hermes response from `~/hermes-thread`: `THREAD_HERMES_OK`
- remote dossier-grounding probe against Alex and Northview details: matched
  open loops and after-hours routing
- Inkbox identity visibility check: `thread` resolved with iMessage enabled
- Thread gateway launch: running as `ai.hermes.thread.gateway`
- 2026-07-01 local `npm test`: passed, 6 files / 51 tests
- 2026-07-01 local `npm run build`: passed, Vite emitted the production bundle
- 2026-07-01 `python3 -m py_compile scripts/setup-hermes-thread-remote.py`:
  passed
- 2026-07-01 remote Thread gateway check: `launchctl list` showed
  `ai.hermes.thread.gateway`, and `lsof` showed PID `79043` listening on
  `127.0.0.1:8788`
- 2026-07-01 no-hint music prompt from the Thread workspace returned a visible
  Spotify-backed reply: `I found this on Spotify: "Lovely Day" by Bill
  Withers.`

## 2026-06-28 Context Fix

An iMessage test showed Thread answering a class-schedule question as if it had
no prior dossier. Root cause: the launchd plist started the gateway with
`WorkingDirectory=~/hermes-thread`, while the project context and dossier paths
live under `~/hermes-thread/workspace/thread-canary`.

Fix:

- changed the launchd plist generator to use the copied repo as
  `WorkingDirectory`
- added an always-on Week 7 hot context to `.hermes.md` for Alex's class
  schedule and current collision
- added Cedar Falls, IA `50613` as the demo ZIP/locality anchor in `.hermes.md`
  and `docs/demo/THREAD_DOSSIER_INDEX.md`
- regenerated `~/hermes-thread/SOUL.md` from the updated `.hermes.md`

## External Tools Status

- Inkbox/iMessage: enabled and live.
- Spotify: enabled for Thread and authenticated with OAuth PKCE. The Hermes
  native handler returned `Here Comes The Sun - Remastered 2009` by The
  Beatles, and the Codex app-server path returned the same result through the
  `hermes-tools` MCP bridge.
- Codex app-server bridge: `~/.codex/config.toml` now has a managed
  `mcp_servers.hermes-tools` entry. The remote bridge was patched to infer the
  active Hermes home from cwd, discover plugin tools, expose the seven
  `spotify_*` tools, and synthesize FastMCP signatures from Hermes JSON schemas.
  `scripts/setup-hermes-thread-remote.py` re-applies that bridge patch.
- Codex product behavior: `AGENTS.md` was added because the Codex app-server
  runtime reads that workspace instruction file directly. A no-hint music prompt
  now used Spotify and returned: `Found this on Spotify: "Golden" by Harry
  Styles...`
- Weather: no dedicated Hermes weather plugin was present during this pass.
  Thread can still use the Cedar Falls `50613` locality anchor for web-backed
  weather lookups if web/search tools are available.

## 2026-07-01 Wrap-up State

Repo-side handoff artifacts are:

- `.hermes.md`: primary Hermes/Thread product context, dossier contract, hot
  Week 7 context, Cedar Falls `50613` locality anchor, and Spotify-first music
  behavior.
- `AGENTS.md`: Codex app-server instruction surface. Required because the
  Codex runtime reads workspace instructions directly and `.hermes.md` alone did
  not force Spotify-backed music behavior.
- `docs/demo/THREAD_DOSSIER_INDEX.md`: compact routing map for Alex and
  Northview dossier files plus structured CSV artifacts.
- `scripts/setup-hermes-thread-remote.py`: repeatable m3ultra setup script for
  the separate `~/hermes-thread` home. It now checks that `.hermes.md`,
  `AGENTS.md`, and the dossier index are present before staging the runtime.
- `docs/deploy/2026-06-28-hermes-thread-migration.md`: this durable handoff.

Live state as of this wrap-up:

- Thread remains separate from Ozy under `~/hermes-thread`.
- Launchd label is `ai.hermes.thread.gateway`.
- The live workspace is
  `~/hermes-thread/workspace/thread-canary`.
- Inkbox is connected as identity `thread` through its private runtime tunnel.
- Spotify is authenticated and usable through the Codex app-server path via
  `hermes-tools` MCP.
- No dedicated weather plugin was found; weather remains web-backed.

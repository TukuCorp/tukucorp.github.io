# tstack

full_name: TukuCorp/tstack
description: My agent setup: skills, agents, hooks and sanitized configs for Claude Code, Codex, Opencode, Hermes and omp
homepage: None
language: Python  size_kb: 3276  branch: main
created: 2026-10-04T07:38:28Z  pushed: 2026-12-01T22:24:32Z  updated: 2026-11-12T04:31:09Z
stars: 0  forks: 0

## Languages
Python: 1916135 bytes (83.87%)
HTML: 277560 bytes (12.15%)
TypeScript: 29480 bytes (1.29%)
PowerShell: 26591 bytes (1.16%)
GLSL: 21912 bytes (0.96%)
JavaScript: 10146 bytes (0.44%)
Shell: 1389 bytes (0.06%)
AutoHotkey: 1369 bytes (0.06%)
Batchfile: 178 bytes (0.01%)

## README
name: README.md  size: 6773
# tstack

My agent setup — skills, agents, commands, hooks, instruction files and (sanitized) configs —
for the coding agents I run on Windows, plus the Herdr app (herdr-app + herdr-core `hc`) they run in
and the noctty terminal config. `bootstrap.ps1` rebuilds the whole setup on a new machine.

| Folder | Tool | Live location |
|---|---|---|
| `claude/` | Claude Code | `~/.claude` (`skills-synced/` = my skills synced from claude.ai) |
| `codex/` | OpenAI Codex | `~/.codex` |
| `opencode/` | Opencode | `~/.config/opencode` |
| `hermes/` | Hermes | `~/.hermes`, the disk-cleanup cron script (`live-scripts/`) + workflow skills from `%LOCALAPPDATA%/hermes/skills` (software-development, opencode, research, engineering, gloop, unslop) |
| `agy/` | Antigravity CLI | `~/.gemini/GEMINI.md`, `~/.gemini/config/skills`, `~/.gemini/config/mcp_config.json`, `~/.gemini/config/skills.json` |
| `shared/` | cross-tool | `~/AGENTS.md` |
| `noctty/` | noctty terminal | `%LOCALAPPDATA%/noctty/config.ghostty` + `~/.config/noctty` (`dotconfig/`: shaders, backgrounds) |
| `ahk/` | AutoHotkey v2 | `~/.config/ahk/herdr-toggle.ahk`: Home hides/shows the Herdr app window (terminals keep running in herdr-core); bootstrap adds a Startup shortcut |
| `herdr/` | Herdr app | `app/`: `~/.config/herdr-app` keys, settings, `tui` layout, custom mods and `AGENTS.local.md` (the app regenerates its AGENTS.md, built-in mods and themes on start). `check-watchdog/`: `%LOCALAPPDATA%/herdr-watchdog`, a task that kills `herdr-app check` processes older than 10 min; its README has the 2026-11-27 runaway-check incident |
| `machine/` | global CLIs, shell | `packages.json`: npm / bun / uv tools installed globally; `powershell/`: Windows PowerShell `$PROFILE` (`codex` proxy wrapper, `claude-code-mode` launcher for experimental Code Mode) |

**Each harness is self-contained** (since 2026-11-24): it loads and runs only files in its own
folders. The shared `~/.agents/skills` pool is retired, every harness has its own skill copies with
its own self-paths, Opencode runs with `OPENCODE_DISABLE_CLAUDE_CODE=1` (user env var) so it ignores
`~/.claude`, and `tests/test_self_contained.py` fails on any rule or skill that points into another
harness (orchestration skills such as necro, coop and reflect are exempt by name).
`grill-with-ui` (vendored, skipped by sync) is a git clone at `~/.claude/skills/grill-with-ui` with
plain copies in the other harnesses; on a new machine, clone it there and copy it.

**agy (Antigravity CLI)** is a full peer since 2026-11-23: `agy/GEMINI.md` holds every Codex section
verbatim (self-paths aside) plus the Claude Code workflow sections (a test enforces it), `agy/skills`
holds all its skills (`agy/skills.json` adds no extra folders), and `agy/mcp_config.json` registers browse (officecli and powerpoint disabled).
Sign in once on a new machine;
`agy/settings.json` carries the default model (Gemini 4 Neon Medium) and `showThinking: true` without `trustedWorkspaces`, and `bootstrap.ps1` sets `AGY_CLI_AUTO_COMPACT_OVERRIDE=400000` (user env var).

This repo is a **mirror**, not the source of truth: `sync.py` rebuilds each folder from the
live files, so edit skills where the tool reads them and let the sync pick them up.

## What is never published

- Auth files, sessions, history, logs, caches, databases, `.env`, backups (`*.bak*`), drafts, disabled files.
- Values under secret-looking keys (`*key*`, `*token*`, `*secret*`, `auth`, `password`, …) and whole
  `env` / `headers` / `environment` blocks in configs → `<REDACTED>`.
- Email addresses → `<EMAIL>`; names and IDs listed in a private, gitignored redaction map → placeholders.
- The Windows username in paths → `C:\Users\<USER>` (restored to the new machine's username).
- Anthropic-authored skills synced from claude.ai (not mine to redistribute).
- Agent memory (Claude, Codex, Hermes): it names clients and accounts, so it lives in the private wiki repo.

Before anything is committed, every file is scanned for secret shapes (API keys, GitHub/Slack/AWS/Google
tokens, JWTs, private keys). Any hit aborts the run.

## Usage

```sh
python sync.py           # rebuild + scan (no git)
python sync.py --push    # rebuild + scan + commit + push
python restore.py --dry-run   # what restoring onto this machine would change
python -m unittest discover -s tests
```

A Windows scheduled task (`tstack-sync`, Sundays 09:00) runs `run-sync.cmd`, which calls
`sync.py --push` and appends to `.private/sync.log`.

## New machine

```powershell
winget install --id Git.Git -e
git clone https://github.com/TukuCorp/tstack; cd tstack
powershell -ExecutionPolicy Bypass -File bootstrap.ps1 -DryRun   # see what it would do
powershell -ExecutionPolicy Bypass -File bootstrap.ps1
```

`bootstrap.ps1` skips anything already installed, so it is safe to re-run:

1. **winget**: Git, GitHub CLI, Node LTS, Python, uv, Bun, noctty, AutoHotkey v2, JetBrainsMono Nerd Font,
   Helium (the daily browser; browse and Claude in Chrome run in it, Chrome stays as fallback).
2. **Agent CLIs** via each project's official installer: Claude Code, Codex, the Herdr app (which adds herdr-core), Hermes, agy.
3. **Global packages** from `machine/packages.json` (npm, bun, uv tools).
4. **Configs** via `restore.py` (below).
5. **Home toggle** for the Herdr app window (AutoHotkey Startup shortcut), then agent-browser's Chrome
   for headless browsing.
6. **Wiki**: clones the private `TukuCorp/wiki` to `~/wiki` once `gh` is signed in, restores the
   Claude/Codex/Hermes memory stores from it when they are empty, and registers its daily `wiki-sync` task.

Then sign in to each tool and fill the values `restore.py` listed.

Hermes cron jobs are not mirrored (they hold client details). The one tied to a mirrored script is
the weekly disk cleanup (`hermes/live-scripts/disk-cleanup.py`: deterministic safe clean, then a
Herdr app space (a hidden hc terminal when the window is closed) with a file-tools-only Hermes agent on `deepseek-v4.1-flash` that ranks what's left).
Recreate it with:
`hermes cron create "0 10 * * 0" --name "Weekly Disk Cleanup (Sunday)" --no-agent --script disk-cleanup.py --deliver origin --catch-up on`

`restore.py` (`--dry-run` to preview) is the reverse of `sync.py`: every file goes back to the path
it came from, `<USER>` becomes the current username, and a live file it changes is backed up as
`*.bak-tstack-<timestamp>`. Files that still hold placeholders it can't reverse (`<REDACTED>`,
`<EMAIL>`) only fill gaps: an existing live copy always wins, and newly written ones are listed for
you to fill in. Copy `.private/redactions.json` over from the old machine first and its
placeholders are reversed too. Run on the machine it came from, `restore.py` changes nothing.


## Tree summary
entries: 1365
top opencode: 273
top hermes: 261
top codex: 254
top claude: 243
top agy: 230
top transcripts-YTP-Agents: 25
top (root file): 23
top herdr: 20
top noctty: 10
top tests: 9
top machine: 7
top .verify: 6
top research: 2
top ahk: 1
top shared: 1
ext .md: 535
ext .py: 228
ext .txt: 38
ext .json: 25
ext .yaml: 19
ext .html: 16
ext .srt: 11
ext .ps1: 8
ext .toml: 7
ext .ts: 5
ext .yml: 5
ext .pptx: 5
ext .xlsx: 5
ext .docx: 5
ext .csv: 5
ext .glsl: 3
ext .woff2: 2
ext .js: 2
ext .png: 2
ext .gitattributes: 1
ext .gitignore: 1
ext .ahk: 1
ext .sh: 1
ext .bashrc: 1
ext .ghostty: 1
ext .jsonc: 1
ext .ini: 1
ext .cmd: 1

## Root files
.gitattributes  (72 bytes)
.gitignore  (57 bytes)
README.md  (6773 bytes)
bootstrap.ps1  (10488 bytes)
pytest.ini  (162 bytes)
render_design_mirrors.py  (3522 bytes)
restore.py  (5023 bytes)
run-sync.cmd  (178 bytes)
sync.py  (18580 bytes)

## Images / previews (png jpg jpeg gif svg webp mp4 pdf)
count: 2
noctty/dotconfig/backgrounds/pcb-dark.png  (323916 bytes)
noctty/dotconfig/bg-blur.png  (415011 bytes)

## HTML files
count: 16
agy/skills/design/assets/picker.html  (13148 bytes)
agy/skills/explain/assets/explainer-template.html  (21337 bytes)
agy/skills/report/assets/final-report-template.html  (17276 bytes)
agy/skills/report/assets/report-template.html  (17769 bytes)
claude/skills-synced/report/assets/final-report-template.html  (17276 bytes)
claude/skills-synced/report/assets/report-template.html  (17769 bytes)
claude/skills/design/assets/picker.html  (13148 bytes)
claude/skills/explain/assets/explainer-template.html  (21337 bytes)
codex/skills/design/assets/picker.html  (13148 bytes)
codex/skills/explain/assets/explainer-template.html  (21337 bytes)
codex/skills/report/assets/final-report-template.html  (17276 bytes)
codex/skills/report/assets/report-template.html  (17769 bytes)
hermes/skills/explain/assets/explainer-template.html  (21337 bytes)
hermes/skills/software-development/design/assets/picker.html  (13148 bytes)
opencode/skills/design/assets/picker.html  (13148 bytes)
opencode/skills/explain/assets/explainer-template.html  (21337 bytes)

## Commits (first page)
2026-12-01T22:24:29Z  coop: depth, build and labor modes for quota-aware runs; necro names coop
2026-12-01T21:25:58Z  necro: --goal/--plain prompt modes and --horde sharded mode in all 5 harnesses
2026-12-01T03:16:18Z  tighten Simplicity First rule (scarce-budget philosophy) across all harnesses
2026-11-30T09:00:52Z  sync 2026-11-30: herdr mod-color rule in AGENTS.local.md, agy auto-update env in profile, necro skill
2026-11-30T02:55:51Z  sync 2026-11-30
2026-11-30T02:45:57Z  sync 2026-11-30
2026-11-30T02:41:32Z  sync 2026-11-30
2026-11-29T22:17:57Z  auto backup 2026-11-30_05:17
2026-11-29T02:45:44Z  sync 2026-11-29
2026-11-28T11:14:43Z  Merge pull request #1 from TukuCorp/hermes-gateway-watchdog
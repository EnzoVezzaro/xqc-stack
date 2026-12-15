<p align="center">
  <img src="./docs/assets/a_dynamic_saturated_neon_gaming_streamer_thumbnai.png" width="100%" alt="xQc Stack — Let Him Cook" />
</p>

# xQc Stack — LET HIM COOK 🔥

> Chaotic prompts. Serious engineering. **16 real open-source agent skills and one main command.**

[![Validate Skills](https://github.com/EnzoVezzaro/xqc-stack/actions/workflows/checks.yml/badge.svg)](https://github.com/EnzoVezzaro/xqc-stack/actions/workflows/checks.yml) · [Landing page](https://enzovezzaro.github.io/xqc-stack/) · [Skills](skills/) · [Contribute](CONTRIBUTING.md)

**Unofficial fan project.** Inspired by public discussions of xQc experimenting with AI coding workflows, not a verbatim transcription or endorsement. The instructions are original, tool-aware and designed to produce auditable outcomes, not just memes.

## Install in 30 seconds

**Pick your coding agent, install the skills, and tell it to cook.** Clone once:

```bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
```

### Install to your user account

| Harness | Install command | Where it goes | Invoke |
|---|---|---|---|
| **Claude Code** | `python3 scripts/install.py --harness claude` | `~/.claude/skills/` | `/let-him-cook your task` |
| **Codex** | `python3 scripts/install.py --harness codex` | `~/.agents/skills/` | `$let-him-cook your task` |
| **Cursor** | `python3 scripts/install.py --harness cursor` | `~/.cursor/skills/` | select `/let-him-cook` or name the skill |
| **OpenCode** | `python3 scripts/install.py --harness opencode` | `~/.config/opencode/skills/` | say `Use the let-him-cook skill to build...` |
| **Gemini CLI** | `python3 scripts/install.py --harness gemini` | `~/.gemini/skills/` | ask to use `let-him-cook` |
| **All above** | `python3 scripts/install.py --harness all` | each native user directory | see each harness |

**Verify** with `python3 scripts/install.py --harness codex --verify` (substitute your chosen harness), then start or reload your coding agent.

### Install for just one project

```bash
python3 scripts/install.py --harness claude --project /absolute/path/to/your/project
python3 scripts/install.py --harness claude --project /absolute/path/to/your/project --verify
```

Change `claude` to `codex`, `cursor`, `opencode` or `gemini`. Project-local installs write to the corresponding hidden skill directory in that project. **Dry-run first** with `--dry-run`; existing skill folders are preserved by default, and `--force` replaces only explicitly selected matching skill folders.

### Claude Code plugin installation

A plugin is available as an alternative to manual skills:

```text
/plugin marketplace add EnzoVezzaro/xqc-stack
/plugin install xqc-stack@xqc-stack
```

Then invoke `/xqc-stack:let-him-cook ...`. Plugins use a namespace; manual skill installs do not. The repository also includes a Cursor plugin manifest; Cursor marketplace discovery requires listing the plugin and is **not** equivalent to the manual install command.

### All installation and usage guides

[Claude Code](docs/harness/claude-code.md) · [Codex](docs/harness/codex.md) · [Cursor](docs/harness/cursor.md) · [OpenCode](docs/harness/opencode.md) · [Gemini CLI](docs/harness/gemini-cli.md) · [Other agents](docs/harness/generic.md) · [First cook tutorial](docs/quickstart.md)

## Use: one skill to rule the kitchen

Invoke **[`let-him-cook`](skills/let-him-cook/SKILL.md)** for most substantial engineering tasks. It reads your objective, routes to relevant companion skills, builds, checks and reports what actually happened.

```text
/let-him-cook build a playable platformer and verify the restart flow      # Claude manual
/xqc-stack:let-him-cook fix my game and run the tests                     # Claude plugin
$let-him-cook measure and fix rendering lag                               # Codex
/let-him-cook reproduce the bug, then fix it                              # Cursor skills
Use the let-him-cook skill to implement this level selector             # OpenCode
```

For individual tasks invoke `mega-cook`, `swarm-it`, `rage-translator`, `play-your-game` and other skill IDs directly using the syntax for your harness. Skills are **instructions**, not special executable shell commands; actual actions depend on tools and permissions.

## Skills

- **[let-him-cook](skills/let-him-cook/SKILL.md)** — Main entry point. Routes to relevant skills, performs work, verifies it and reports evidence.

- **[mega-cook](skills/mega-cook/SKILL.md)** — Iterative implementation loop. Use when a user asks an agent to build a feature end-to-end and keep improving until acceptance tests pass.
- **[swarm-it](skills/swarm-it/SKILL.md)** — Parallel implementation without chaos. Use when a task contains independent workstreams that can be delegated to multiple coding agents.
- **[rage-translator](skills/rage-translator/SKILL.md)** — Turn chaotic requests into engineering plans. Use when a messy, emotional, slang-heavy or voice-transcribed prompt needs conversion into actionable specifications.
- **[10x-it](skills/10x-it/SKILL.md)** — Measured optimization instead of vibes. Use when asked to make a game, website, tool or agent dramatically faster or better.
- **[find-the-fun](skills/find-the-fun/SKILL.md)** — Rapid game mechanic discovery. Use when prototyping a game idea to discover whether its core loop is actually fun.
- **[play-your-game](skills/play-your-game/SKILL.md)** — Real gameplay smoke testing. Use when a coding agent needs to launch and play a game to verify game mechanics.
- **[game-bible](skills/game-bible/SKILL.md)** — Persistent game design memory. Use when maintaining continuity of game design, controls, levels and agent decisions across long sessions.
- **[do-the-git-thing](skills/do-the-git-thing/SKILL.md)** — Safe Git workflow. Use when an agent needs to inspect, commit, branch or prepare a pull request in a repository.
- **[go-agane](skills/go-agane/SKILL.md)** — Recover from failed attempts. Use when an implementation, tool call or build repeatedly fails and needs a different approach.
- **[make-it-look-like-this](skills/make-it-look-like-this/SKILL.md)** — Visual-reference implementation. Use when translating a screenshot, design reference or visual inspiration into working frontend code.
- **[watch-me-do-it](skills/watch-me-do-it/SKILL.md)** — Gameplay video into specification. Use when a user provides a gameplay clip or recording and asks an agent to replicate movements or interactions.
- **[f5-debug-menu](skills/f5-debug-menu/SKILL.md)** — In-game live tuning overlay. Use when implementing a game developer overlay for live tuning and debugging.
- **[never-again](skills/never-again/SKILL.md)** — Turn corrections into durable rules. Use after repeated user feedback or recurring bugs to capture stable guardrails for future agent sessions.
- **[five-prototypes](skills/five-prototypes/SKILL.md)** — Compare multiple viable implementations. Use when the user asks for several quick prototypes before choosing an architecture or feature direction.
- **[wrong-agent-andy](skills/wrong-agent-andy/SKILL.md)** — Environment and harness sanity check. Use when commands seem to target the wrong project, branch, machine, tool or coding agent.

## How it works

Each `skills/<name>/SKILL.md` contains agent-readable YAML frontmatter and an executable *workflow instruction* (not arbitrary executable software). Agents can follow those steps using whatever tools their harness actually provides. If a tool is unavailable, the skill tells the agent to explain the limitation rather than fabricate results.

## Landing page

Static, zero-build site in [`docs/`](docs/). To preview, run `python3 -m http.server 8080 --directory docs` and open http://localhost:8080. For public hosting, enable GitHub Pages under **Settings → Pages → Deploy from a branch → main /docs**. This setting requires repository administration access; committing the site alone does not enable Pages.

## Evidence and attribution

The name and humor reference xQc's public persona. No claim is made that the original video proves every workflow in this collection; skill names and implementations are original creative extrapolations. Video shared as inspiration: https://www.youtube.com/watch?v=I_DQY3v5Hfo . Official platforms and logos belong to their respective owners.

## License

MIT © 2026 Enzo Vezzaro and contributors. Not affiliated with, sponsored by or endorsed by xQc, his representatives, OpenAI, Anthropic, or any other named company.

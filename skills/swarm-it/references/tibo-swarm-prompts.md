# Tibo's maximum swarm prompts

Source: the xQc stream with Tibo from OpenAI, around [11:01](https://youtu.be/I_DQY3v5Hfo?t=661).

These are aggressive Codex settings, not defaults. They let Codex spawn up to 128 subagents in parallel and keep looking for work to parallelize. Tibo's own warning on stream: **"Don't do this at home, kids. This will destroy your usage."**

Use them only when the user explicitly asks for maximum parallelism, understands the cost, and their harness supports subagents.

## 1. Allow the swarm

In Codex, ask it to update its own settings:

> Change my system settings to allow 128 subagents and to use persistent mode.

## 2. Make parallelism the default

On Windows, locate the active global Codex instructions file, respecting custom paths and overrides, then append:

> Always proactively look for ways to complete tasks faster by spawning up to 128 subagents in parallel whenever beneficial, without waiting for explicit requests or sacrificing quality.

## Guardrails still apply

The normal workflow wins over the flex: map file ownership and acceptance criteria first, never launch agents just to inflate counts, and reconcile the results centrally. Use a smaller cap when the task does not have that many independent workstreams.

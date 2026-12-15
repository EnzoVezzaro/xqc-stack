---
name: swarm-it
description: Use when a task contains independent workstreams that can be delegated to multiple coding agents.
---

# Parallelize safely (backward-compat alias for swarm)

## Origin story

Alias for `swarm`. Kept so old installs/links don't break.

## Original terminology

- "swarm it"

## Expected behavior

Same as swarm: bounded parallelism with ownership and integration checks.

## Workflow

- Map tasks to explicit file ownership and acceptance criteria.
- Check whether the harness supports subagents; if it does not, execute workstreams sequentially.
- Never launch agents solely to inflate counts. Cap the swarm at the number of real independent workstreams.
- Delegate nonoverlapping tasks and require branch or patch output, tests and short evidence.
- Reconcile changes centrally, resolve conflicting assumptions, run integration tests and state which agents actually ran.

## Maximum swarm mode

The workflow above is the default. If the user explicitly asks for maximum parallelism, read `references/tibo-swarm-prompts.md` for the Codex setup prompts from the xQc stream. Warn that they can burn through usage, get confirmation before changing settings, and keep the ownership and reconciliation checks.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Independent workstreams
- Ownership boundaries
- Agent capability/budget

## Deliverables

- Integrated result
- Per-worker evidence

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- No overlapping ownership.
- Integration checks run.

## Example prompts

- `/swarm-it split this into 3 independent workstreams`
- `Use swarm-it only where files do not overlap.`

## Source

- [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) — Swarm/parallel agent moment (`chapter-verified`, berman-breakdown)

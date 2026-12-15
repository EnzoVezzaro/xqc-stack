---
name: swarm
description: "Use when a task has independent workstreams that can be delegated to multiple coding agents in parallel. Trigger on \"swarm\", \"use agents\", \"parallelize this\", or when file ownership is separable."
---

# Split work across parallel agents without chaos

## Origin story

The point where one agent becomes many. The clip made "agent swarm" look like magic; the useful version is bounded parallelism with file ownership.

## Original terminology

- "swarm", "agents", "spin up workers"

## Expected behavior

Spawns/uses parallel workers only when real and independent; otherwise runs sequentially and reports that honestly.

## When to use

There are 2+ independent tasks with non-overlapping files or clear interfaces.

## Workflow

1. Map workstreams to explicit file ownership, interfaces, and acceptance criteria.
2. Check harness capability: only spawn real subagents if the environment supports them; otherwise run sequentially and say so.
3. Cap agent count at the number of real independent workstreams. Never spawn agents for theatre.
4. Give each worker a bounded brief: goal, owned files, do-not-touch files, tests to run, evidence to return.
5. Reconcile outputs centrally: review diffs, resolve conflicts, run integration tests.
6. Report which agents actually ran, what each produced, and what was merged.

## Required inputs

- Task decomposition
- Agent/subagent capability
- Budget/permission limits

## Deliverables

- Integrated changes
- Per-worker evidence
- Conflict/resolution notes

## Failure handling

- If agents overlap, stop and re-split ownership.
- If no subagent tool exists, execute sequentially.

## Verification

- No conflicting edits remain; integration tests/build pass.
- Each claimed worker has produced evidence.

## Example prompts

- `/swarm split the UI, API, and tests across agents`
- `Use swarm for these three independent modules; cap at 3 agents.`

## Source

- [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) — Swarm/coding-agent parallelism moment. (`chapter-verified`, berman-breakdown)
- [06:25:37](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=23137s) — Multiple game iterations / parallel work context in long stream. (`chapter-verified`, xqc-8hr)

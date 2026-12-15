---
name: dont-swarm-everything
description: "Use when someone wants to throw agents at a task that is small, coupled, or sequential. Trigger on \"dont swarm everything\", \"should we parallelize\", \"is this worth agents\"."
---

# Know when not to parallelize

## Origin story

The restraint arc: not every task deserves 47 agents and a merge conflict.

## Original terminology

- "don't swarm everything", "overkill"

## Expected behavior

Chooses sequential execution when coordination cost beats parallelism.

## When to use

Parallelism would add coordination cost without real speedup.

## Workflow

1. Check if tasks share files/state or have strict ordering dependencies.
2. Estimate coordination overhead vs expected speedup.
3. If coupled, run sequentially with clear checkpoints.
4. If only part is parallelizable, split only that part.
5. State the reason for not swarming in one sentence.
6. Use swarm/zerg-mode only when independence is real.

## Required inputs

- Task list
- Dependency graph
- Harness capability

## Deliverables

- Go/no-go parallelism decision
- Execution plan

## Failure handling

- If uncertain, default to sequential.
- If user insists on swarm, cap small and isolate ownership.

## Verification

- No parallel agents launched for dependent tasks.
- Decision rationale recorded.

## Example prompts

- `/dont-swarm-everything this is a 3-line bug fix`
- `Should we swarm this refactor or just do it?`

## Source

- [04:25](https://x.com/alexmichael/status/2132289701050532012) — Advice against over-swarming (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)

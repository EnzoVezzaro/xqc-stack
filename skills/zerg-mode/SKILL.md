---
name: zerg-mode
description: "Use when a large backlog can be split into many small independent tasks and the user explicitly wants aggressive parallelism. Trigger on \"zerg mode\", \"max swarm\", \"spawn many agents\", \"go wide\"."
---

# Bounded large-scale agent orchestration

## Origin story

The maximum-overdrive version of swarm: many small tasks, many workers, one scoreboard.

## Original terminology

- "zerg", "zerg mode", "go wide"

## Expected behavior

Runs waves of bounded parallel workers with a merge/integration pass and a scoreboard.

## When to use

Many independent tasks exist and the user explicitly opts into high parallelism.

## Workflow

1. Confirm explicit user intent and cost/rate-limit risk before spawning many agents.
2. Build a task queue with tiny, testable units and strict file ownership.
3. Set max concurrency to the safe harness/budget limit; never exceed real independent tasks.
4. Launch workers in waves; collect patch/branch output and tests from each.
5. Run a central integration pass after each wave; stop spawning if merge conflicts or failures dominate.
6. Produce a scoreboard: queued, running, done, failed, merged, blocked.

## Required inputs

- Backlog/task queue
- Explicit parallelism consent
- Concurrency/budget cap

## Deliverables

- Wave execution log
- Merged results
- Scoreboard

## Failure handling

- If rate-limited or thrashing, halve concurrency.
- If tasks are not independent, fall back to swarm or sequential.

## Verification

- Every merged task has evidence.
- No orphaned workers; queue is drained or explicitly paused.

## Example prompts

- `/zerg-mode split these 20 fixes across agents, max 8 at a time`
- `Go wide on this backlog but cap at 6 workers and merge in waves.`

## Source

- [10:28](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=628s) — Large-scale swarm/"zerg" orchestration moment. (`chapter-verified`, berman-breakdown)

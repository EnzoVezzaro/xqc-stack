---
name: token-andy
description: "Use when agents are spawning too many workers, burning tokens, or running expensive parallel work without budget. Trigger on \"token andy\", \"too many agents\", \"cap the swarm\", \"this is burning tokens\"."
---

# Control swarm size and token burn

## Origin story

The "too many agents, too much burn" correction. Swarms are cool until the meter melts.

## Original terminology

- "token andy", "too many tokens", "chill on agents"

## Expected behavior

Caps worker count/model usage to the actual task and reports the chosen cap.

## When to use

Parallelism or model usage is exceeding the task's value.

## Workflow

1. Measure the real workstreams: count independent tasks that actually need separate agents.
2. Set a hard cap: max agents = min(requested, independent workstreams, budget/permission limit).
3. Prefer sequential execution for dependent tasks or tiny fixes.
4. Use cheaper/faster models for scouting or routine subtasks when the harness allows model selection.
5. Stop idle agents and avoid re-spawning for the same failing task without new evidence.
6. Report actual agent count, why that number was chosen, and what was not parallelized.

## Required inputs

- Task graph
- Agent/model budget
- Harness limits

## Deliverables

- Bounded execution plan
- Actual spend/agent count report

## Failure handling

- If budget is unknown, default conservative (1-3 agents) and state assumption.
- If harness cannot cap agents, run sequentially.

## Verification

- No more agents than workstreams.
- No duplicate workers on same files.

## Example prompts

- `/token-andy cap this at 3 agents max`
- `We are burning tokens — run sequentially unless tasks are independent.`

## Source

- [09:09](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=549s) — Token/resource control around swarm usage. (`chapter-verified`, berman-breakdown)

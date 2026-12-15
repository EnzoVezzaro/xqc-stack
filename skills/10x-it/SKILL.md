---
name: 10x-it
description: Use when asked to make a game, website, tool or agent dramatically faster or better.
---

# Make it measurably better, not vaguely better

## Origin story

The dramatic improvement ask. Funny name, serious rule: measure before and after.

## Original terminology

- "10x it", "make it 10x better"

## Expected behavior

Defines a baseline metric, profiles, changes one thing, and reports measured delta.

## Workflow

- Define baseline and success metrics (latency, memory, FPS, completion, quality).
- Capture environment and repeatable benchmark method.
- Profile bottlenecks before changing code.
- Make one change at a time, rerun comparable measurements and preserve a regression test.
- Report percentage differences, variance, tradeoffs and whether the dramatic target was reached; do not fabricate a 10x result.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Metric to improve (latency, FPS, memory, size, etc.)
- Baseline workload/command
- Target or "as much as safely possible"

## Deliverables

- Baseline numbers
- After numbers
- Change summary and tradeoffs

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Same benchmark run before and after.
- Numbers are reported with units and conditions.

## Example prompts

- `/10x-it profile this endpoint and make it measurably faster`
- `Make this level load 10x faster, but prove it with numbers.`

## Source

- [04:17](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=257s) — "10x it" ambitious improvement moment (`chapter-verified`, berman-breakdown)

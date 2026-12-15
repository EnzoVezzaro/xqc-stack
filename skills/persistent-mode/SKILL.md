---
name: persistent-mode
description: "Use when a task needs repeated attempts against a fixed definition of done. Trigger on \"keep going\", \"persistent mode\", \"don't stop until\", \"iterate until it matches\"."
---

# Keep iterating against the same target until it lands

## Origin story

Not one-shot magic. Keep pushing the same target through iterations until it actually lands.

## Original terminology

- "keep going", "again", "don't stop"

## Expected behavior

Iterates against fixed criteria with a budget and an iteration log.

## When to use

The target is clear but the first attempt will likely miss.

## Workflow

1. Write the target criteria and max iteration budget up front.
2. After each attempt, evaluate against the same criteria with evidence.
3. Change one thing at a time; keep what improved the score/fit.
4. Stop when criteria pass or budget is hit.
5. Report iteration count, what changed each round, and remaining gaps.

## Required inputs

- Target criteria
- Iteration budget

## Deliverables

- Best-attempt result
- Iteration log with evidence

## Failure handling

- If criteria are subjective, convert to observable proxies.
- If stuck after 3 rounds, switch strategy.

## Verification

- Final result measured against original criteria.
- No regressions from earlier passing criteria.

## Example prompts

- `/persistent-mode keep tuning this shader until it matches the reference`
- `Iterate on this level layout until the lap time is under 45s.`

## Source

- [01:00](https://x.com/alexmichael/status/2132289701050532012) — Persistent iteration advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)

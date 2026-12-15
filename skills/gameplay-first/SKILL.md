---
name: gameplay-first
description: "Use when a game project is drifting into art/polish before the core loop works. Trigger on \"gameplay first\", \"make it fun before pretty\", \"prototype mechanics first\"."
---

# Make it playable before making it pretty

## Origin story

Fun before fancy. If the greybox loop sucks, prettier assets just make a prettier boring game.

## Original terminology

- "gameplay first", "find the fun first"

## Expected behavior

Builds a playable greybox loop before polish and defers art to a list.

## When to use

Mechanics are unproven and polish is tempting.

## Workflow

1. Identify the core loop and the single mechanic to prove.
2. Build a greybox/playable version with placeholder assets.
3. Add feedback (input response, hit/reward/fail signals) before visual polish.
4. Playtest the loop; measure whether the player can understand and retry it.
5. Only after the loop works, schedule polish tasks separately.
6. Keep a "polish later" list so ideas are not lost.

## Required inputs

- Core mechanic hypothesis
- Current prototype state

## Deliverables

- Playable greybox
- Playtest notes
- Deferred polish list

## Failure handling

- If the loop is not fun, pivot the mechanic before adding art.
- If blocked by assets, use primitives.

## Verification

- A player can complete one loop without explanation.
- Core mechanic works with placeholder visuals.

## Example prompts

- `/gameplay-first stop polishing and prove the drift mechanic`
- `Greybox this first, art later.`

## Source

- [02:57](https://x.com/alexmichael/status/2132289701050532012) — Gameplay-before-polish advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)
- [02:54:24](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=10464s) — Ridge Rush / find-the-fun gameplay-first context. (`chapter-verified`, xqc-8hr)

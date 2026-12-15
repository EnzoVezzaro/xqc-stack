---
name: style-andy
description: "Use when the project needs a coherent visual style that fits scope, tools, and skills. Trigger on \"style andy\", \"pick a style\", \"art direction\", \"what style should we use\"."
---

# Pick an achievable art/style direction and stick to it

## Origin story

The style conversation: pick an art direction you can actually ship, not a mood board you can't.

## Original terminology

- "style", "make it pretty", "art direction"

## Expected behavior

Chooses an achievable style and documents a small style guide/pilot.

## When to use

Visual direction is undefined or over-ambitious for the current prototype.

## Workflow

1. Inventory constraints: engine, asset pipeline, budget, performance, team skill.
2. Propose 2-3 styles that are achievable with those constraints (e.g. low-poly, flat, pixel, greybox+lighting).
3. Pick one based on readability and production cost; document the choice.
4. Define a small style guide: palette, materials, scale, camera, UI rules.
5. Apply to one scene/screen first as proof, then expand.
6. Avoid claiming "AAA" quality targets for prototype scope.

## Required inputs

- Constraints
- References/mood
- Target platform

## Deliverables

- Chosen style
- Mini style guide
- Pilot scene/screen

## Failure handling

- If assets unavailable, use primitives/greybox with strong lighting and color.
- If performance suffers, simplify materials/effects.

## Verification

- Pilot scene is coherent and runs within budget.
- Style guide is written down.

## Example prompts

- `/style-andy pick a style we can actually ship for this jam game`
- `Choose an art direction that works with UE5 primitives.`

## Source

- [01:26](https://x.com/alexmichael/status/2132289701050532012) — Style/achievable art direction advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)

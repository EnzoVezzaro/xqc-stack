---
name: irl-motion-capture
description: "Use when the user records themselves or describes physical movement to define animations, hitboxes, or game feel. Trigger on \"motion capture\", \"act it out\", \"use this video of me\", \"translate this movement\"."
---

# Turn real-world movement into animation/game requirements

## Origin story

The bedroom-floor reference. Instead of describing an animation badly, show the movement and turn it into game timing/states.

## Original terminology

- "act it out", "like this", "motion capture"

## Expected behavior

Turns a demonstration/clip into a beat sheet and implementation checklist; labels observed vs inferred.

## When to use

A physical demonstration is the reference for an in-game action or animation.

## Workflow

1. Get the reference: video clip, timestamped frames, or step-by-step description. Do not claim to have seen footage you cannot access.
2. Extract key poses/beats in order (anticipation, action, follow-through) and timing.
3. Map beats to game states/animation events (windup, active, recovery, cooldown, hit window).
4. Define measurable parameters: duration, distance, velocity curve, camera shake, input buffer.
5. Implement the smallest playable version first; compare against reference and iterate.
6. Record what was observed vs inferred.

## Required inputs

- Video/clip/description
- Target character/action
- Engine/animation system

## Deliverables

- Movement spec
- Animation/state checklist
- Implemented or stubbed action

## Failure handling

- If no media access, work from user-provided timestamps/description and label assumptions.
- If engine lacks animation tooling, implement timing/logic first.

## Verification

- Action timing matches the specified beat sheet.
- Playtest confirms the feel/sequence.

## Example prompts

- `/irl-motion-capture use this clip to spec the shove animation`
- `I acted out the roll — turn it into a dodge state machine.`

## Source

- [15:04](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=904s) — Physical demonstration / IRL motion reference. (`chapter-verified`, berman-breakdown)
- [05:54:54](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=21294s) — Physical motion demonstrations in Sable Ring segment. (`chapter-verified`, xqc-8hr)
- [06:37:54](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=23874s) — More physical motion demonstrations. (`chapter-verified`, xqc-8hr)

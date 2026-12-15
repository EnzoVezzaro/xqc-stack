---
name: watch-me-do-it
description: Use when a user provides a gameplay clip or recording and asks an agent to replicate movements or interactions.
---

# Show the move; make the agent understand the move

## Origin story

A demonstration is sometimes the spec. Show the move, then make the agent describe and reproduce it.

## Original terminology

- "watch me do it", "like this"

## Expected behavior

Converts clip/description into timestamped observations, state machine, and checklist.

## Workflow

- Inspect video with available vision or media tools; do not claim full viewing from title or transcript.
- Timestamp observed actions, controls, timing, collision responses, camera and animation states.
- Separate observed behavior from inferred mechanics.
- Write a state machine and implementation checklist.
- Prototype movement first and compare recorded behavior to the reference; list unverified assumptions.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Clip/screenshots/description
- Target mechanic to replicate

## Deliverables

- Timestamped/ordered observation notes
- State machine/checklist
- Assumptions

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Observed behavior separated from inferred behavior.
- A concrete implementation checklist exists.

## Example prompts

- `/watch-me-do-it watch this clip and spec the dodge roll`
- `Replicate this movement from the reference video.`

## Source

- [15:04](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=904s) — Demonstrate behavior for the agent to replicate (`chapter-verified`, berman-breakdown)
- [06:44](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: analyze recorded gameplay feedback (`secondary-source`, tan-thariq-clip; clip index timestamp)
- [07:13:54](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=26034s) — Sable Ring animations / reference-driven iteration (`chapter-verified`, xqc-8hr)

---
name: find-the-fun
description: Use when prototyping a game idea to discover whether its core loop is actually fun.
---

# Prototype the fun part before the pretty part

## Origin story

The game-dev compass: if the core loop isn't fun, graphics are just expensive wallpaper.

## Original terminology

- "find the fun", "is it fun yet?"

## Expected behavior

Builds a tiny playable loop, playtests, and gives keep/pivot/kill with evidence.

## Workflow

- Write a one-sentence player fantasy and 30-second core loop.
- Create a tiny playable prototype with placeholder visuals.
- Test input feedback, challenge, recovery and motivation to retry.
- Collect actual playtest feedback where possible; otherwise clearly label hypotheses.
- Iterate one variable per test and prioritize fun over polish.
- Deliver playable instructions and an explicit keep/pivot/kill recommendation.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Player fantasy / core mechanic idea
- Platform/engine constraints

## Deliverables

- Playable prototype or greybox plan
- Playtest notes
- Keep/pivot/kill recommendation

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Core loop can be attempted in under 30 seconds.
- Feedback captured from real run or clearly labeled hypothesis.

## Example prompts

- `/find-the-fun prototype the core loop before adding art`
- `Is this mechanic fun? Build a greybox and test it.`

## Source

- [11:06](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=666s) — Prioritize gameplay over graphics (`chapter-verified`, berman-breakdown)
- [02:33](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: establish the core gameplay loop (`secondary-source`, tan-thariq-clip; clip index timestamp)
- [02:54:24](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=10464s) — Ridge Rush segment (`chapter-verified`, xqc-8hr)

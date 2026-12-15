---
name: raw-prompt
description: "Use when the user gives a voicey, chaotic, stream-of-consciousness prompt that contains useful context. Trigger on \"raw prompt\", \"here is the messy version\", \"I rambled but it has the info\"."
---

# Preserve the raw messy prompt, then structure it

## Origin story

The messy voice-note prompt can be useful context. Don't throw away signal while cleaning it up.

## Original terminology

- raw rant / voice transcript

## Expected behavior

Preserves the raw prompt and produces a structured brief with labeled assumptions.

## When to use

A raw prompt has signal buried in noise.

## Workflow

1. Keep the original prompt intact (quote or preserve).
2. Extract goals, constraints, examples, and emotional priority signals.
3. Separate observed requirements from guesses.
4. Produce a structured brief/spec from it.
5. Ask only the minimum blocking questions; otherwise proceed with labeled assumptions.
6. Do not sanitize away useful domain clues.

## Required inputs

- Raw prompt/transcript

## Deliverables

- Preserved raw prompt
- Structured brief
- Assumptions/questions

## Failure handling

- If prompt is contradictory, list conflicts explicitly.
- If critical info missing, ask one targeted question.

## Verification

- Structured brief covers every concrete requirement from raw prompt.
- Assumptions are labeled.

## Example prompts

- `/raw-prompt here is my messy voice note, turn it into a task`
- `Keep my raw prompt but make it executable.`

## Source

- [04:55](https://x.com/alexmichael/status/2132289701050532012) — Raw prompt/context preservation advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)

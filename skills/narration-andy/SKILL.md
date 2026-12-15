---
name: narration-andy
description: "Use when the game needs narrator/commentary lines, voiceover text, or reactive narration triggers. Trigger on \"narration\", \"voice lines\", \"commentary\", \"narrator reacts\"."
---

# Add or improve game narration and voice lines

## Origin story

The chaotic announcer energy: game events need commentary, but the system has to know when to shut up.

## Original terminology

- "narration", "announcer", "voice guy"

## Expected behavior

Adds event-mapped narration with cooldown/priority rules and testable triggers.

## When to use

A game needs spoken/text narration that reacts to player events.

## Workflow

1. Define narration style, tone boundaries, and trigger events (win, fail, idle, milestone).
2. Write short lines mapped to specific game events/states; avoid copyrighted scripts.
3. Implement a trigger system with cooldowns and priority so lines do not spam.
4. If TTS/audio generation is available, generate assets; otherwise ship text/subtitle events and stub audio.
5. Test trigger conditions in gameplay/simulation.
6. Report which events are covered and which are stubbed.

## Required inputs

- Tone/style
- Event list
- Audio/TTS capability

## Deliverables

- Narration script map
- Trigger implementation
- Test evidence

## Failure handling

- If no audio tooling, provide text/event hooks.
- If style is unclear, propose 3 sample lines for confirmation.

## Verification

- Events fire correct lines once with cooldown.
- No spam/overlap in rapid events.

## Example prompts

- `/narration-andy add sarcastic narrator lines for deaths and wins`
- `Make the announcer react when the player crashes.`

## Source

- [08:10:34](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=29434s) — Game narration segment near end of stream. (`chapter-verified`, xqc-8hr)

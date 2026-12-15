---
name: pedal-to-prompt
description: "Use when the user wants voice/foot-pedal/stream-deck style triggers mapped to agent actions. Trigger on \"pedal\", \"push to talk\", \"hotkey\", \"hands-free\", \"stream deck command\"."
---

# Map hands-free inputs to safe prompt/command actions

## Origin story

The stream setup lore: physical inputs (foot pedal / push-to-talk) become prompt or command triggers.

## Original terminology

- "pedal", "push to talk", "hotkey"

## Expected behavior

Maps a device input to a safe, reversible action with a disable path.

## When to use

A physical input device should trigger a prompt or workflow safely.

## Workflow

1. Identify the input device, OS, and what it can emit (key, MIDI, pedal, macro).
2. Define the exact action mapping and safe defaults (no destructive action on a single tap).
3. Implement/configure the binding using existing OS/tools; prefer reversible actions.
4. Add confirmation or a dry-run mode for risky commands (deploy, delete, send).
5. Test the binding end-to-end and document how to disable it.
6. Never capture or log secrets from microphone/input streams.

## Required inputs

- Device type
- Desired action
- OS/environment

## Deliverables

- Working binding/config
- Safety notes
- Disable/uninstall steps

## Failure handling

- If device drivers/tools are unavailable, provide a config-only plan.
- If action is risky, require confirmation gate.

## Verification

- Input triggers the intended action.
- Risky actions require confirmation; disable works.

## Example prompts

- `/pedal-to-prompt map my foot pedal to "run tests"`
- `Set up a push-to-talk key that pastes a prompt into Codex.`

## Source

- [00:00](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=0s) — Foot pedal setup chapter in the 8-hour stream. (`chapter-verified`, xqc-8hr)

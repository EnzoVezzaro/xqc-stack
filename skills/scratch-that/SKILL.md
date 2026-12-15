---
name: scratch-that
description: "Use when the user changes their mind mid-task, says \"scratch that\", \"undo that part\", \"actually no\", or retracts a requirement while other work should continue."
---

# Handle mid-prompt corrections without losing the good work

## Origin story

The live-stream correction: you asked for one thing, changed your mind mid-flight, and now the agent has to surgically unbake the cake.

## Original terminology

- "scratch that", "actually no", "wait no"

## Expected behavior

Reverts only the retracted part, preserves unrelated work, and reports exactly what changed.

## When to use

Requirements change during execution and partial work must be preserved or rolled back selectively.

## Workflow

1. Identify exactly what is being retracted vs what remains requested.
2. Inspect current diff/state before undoing anything; do not discard unrelated user work.
3. If the retracted work is uncommitted and isolated, revert only those files/hunks. If entangled, surgically edit.
4. Confirm the kept requirements still hold after the rollback.
5. Re-run affected tests/checks.
6. Report what was removed, what was kept, and why.

## Required inputs

- Retraction/correction
- Current working tree state

## Deliverables

- Selective rollback/edit
- Updated status of remaining requirements

## Failure handling

- If changes are entangled, prefer a targeted edit over a broad revert.
- If unsure, show the affected diff and ask before destructive action.

## Verification

- Retracted behavior is gone.
- Kept behavior still passes checks.

## Example prompts

- `/scratch-that drop the multiplayer lobby, keep the car physics`
- `Actually scratch that minimap idea — revert it and continue with the HUD.`

## Source

- [03:37](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=217s) — Mid-prompt correction / "scratch that" moment. (`chapter-verified`, berman-breakdown)

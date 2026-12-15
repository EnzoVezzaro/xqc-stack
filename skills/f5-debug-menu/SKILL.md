---
name: f5-debug-menu
description: Use when implementing a game developer overlay for live tuning and debugging.
---

# Give yourself a tuning panel instead of guessing values

## Origin story

Stop recompiling to tweak one number. Give yourself a debug panel.

## Original terminology

- "F5 menu", "debug menu", "tuning overlay"

## Expected behavior

Adds a gated dev overlay for live tuning with safe defaults/reset.

## Workflow

- Inspect the game's input bindings before choosing an activation key.
- Implement a development-only keyboard-accessible overlay with adjustable speed, gravity, camera, collisions or difficulty as appropriate.
- Clamp numeric ranges and show defaults and reset controls.
- Persist settings only if explicitly requested.
- Disable or gate tools in production, avoid exposing secrets and add a smoke test for toggling and reset.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Values worth tuning
- Input/system constraints
- Dev/prod gating rule

## Deliverables

- Debug overlay/panel
- Default/reset behavior
- Usage note

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Overlay toggles and resets.
- Not exposed in production path by default.

## Example prompts

- `/f5-debug-menu add a dev-only tuning overlay`
- `Give me an F5 panel for speed, gravity, and camera.`

## Source

- [05:51](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: build live gameplay tuning controls (`secondary-source`, tan-thariq-clip; clip index timestamp)

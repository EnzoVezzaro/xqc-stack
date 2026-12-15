---
name: f5-debug-menu
description: Use when implementing a game developer overlay for live tuning and debugging.
---

# In-game live tuning overlay

## Workflow

- Inspect the game's input bindings before choosing an activation key.
- Implement a development-only keyboard-accessible overlay with adjustable speed, gravity, camera, collisions or difficulty as appropriate.
- Clamp numeric ranges and show defaults and reset controls.
- Persist settings only if explicitly requested.
- Disable or gate tools in production, avoid exposing secrets and add a smoke test for toggling and reset.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

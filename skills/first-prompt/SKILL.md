---
name: first-prompt
description: "Use when starting from a vague game/app idea and you need a first working prototype fast. Trigger on \"first prompt\", \"make a prototype\", \"vibe code this\", or when the user has an idea but no spec."
---

# Turn one messy idea into a playable prototype

## Origin story

The "just ask for the thing" moment. xQc starts with a raw idea and gets something on screen before overthinking architecture.

## Original terminology

- "first prompt", "just make it", "vibe code it"

## Expected behavior

Produces a small runnable prototype, states assumptions, and does not pretend missing toolchains exist.

## When to use

The user gives a rough idea and wants something running before polishing.

## Workflow

1. Extract the core fantasy in one sentence: player, goal, obstacle, camera/interaction.
2. Pick the smallest runnable slice (one scene, one mechanic, one win/fail condition). Ask only blocking questions; otherwise assume defaults and label them.
3. Choose the stack already present in the repo; do not introduce a new engine/framework unless requested.
4. Scaffold the minimal project structure and get a blank-but-running build first.
5. Implement the core loop end-to-end before adding art, menus, or secondary systems.
6. Run the project/build/tests that exist. If no runnable target exists, say so and provide the exact command to run.
7. Report what works, what is stubbed, and the next single highest-value iteration.

## Required inputs

- Idea/prompt
- Target platform or existing repo
- Time/complexity budget

## Deliverables

- Running prototype or smallest runnable slice
- Assumptions list
- Run/test commands and results

## Failure handling

- If the idea is too big, cut scope to one mechanic and state the cut explicitly.
- If toolchain is missing, stop at a runnable scaffold and report the missing dependency.

## Verification

- A build/run command completes or a local smoke test passes.
- The core loop is observable (input -> state change -> feedback).

## Example prompts

- `/first-prompt make a drifting game where the road is melting`
- `Use first-prompt: turn this "zombie kart racer" idea into a playable UE5 prototype.`

## Source

- [00:58](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=58s) — Berman frames xQc's initial one-shot game prompt as the starting point. (`chapter-verified`, berman-breakdown)
- [29:33](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=1773s) — GOTY segment - early game prompt/prototype in the long stream. (`chapter-verified`, xqc-8hr)

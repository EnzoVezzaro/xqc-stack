---
name: play-your-game
description: Use when a coding agent needs to launch and play a game to verify game mechanics.
---

# Actually launch the game and play the damn thing

## Origin story

The obvious-but-missed lesson: if you built a game, launch it and press the buttons.

## Original terminology

- "play your game", "test it"

## Expected behavior

Runs a real smoke/playtest when tools exist; otherwise states it could not play it.

## Workflow

- Discover the engine, controls and launch command.
- Check which browser, desktop or game automation tools are available; do not claim to play if none exist.
- Run a deterministic smoke-test route: start, move, interact, fail, restart and win when supported.
- Record actual screenshots/logs only with available tools.
- Log observed bugs with steps to reproduce, severity and fix verification; distinguish static review from real playtesting.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- How to launch the game
- Controls or test route
- What "working" means

## Deliverables

- Playtest notes
- Bugs found with repro steps
- Evidence (logs/screenshots) when available

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Game launched or explicit blocker reported.
- At least one input-to-outcome path exercised.

## Example prompts

- `/play-your-game launch the build and smoke test the jump + restart loop`
- `Actually play the level and tell me what broke.`

## Source

- [04:49](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=289s) — Make the agent test actual gameplay (`chapter-verified`, berman-breakdown)
- [04:11:13](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=15073s) — Game testing segment (`chapter-verified`, xqc-8hr)
- [07:40:20](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=27620s) — Testing and updating segment (`chapter-verified`, xqc-8hr)

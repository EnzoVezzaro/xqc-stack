---
name: game-bible
description: Use when maintaining continuity of game design, controls, levels and agent decisions across long sessions.
---

# Keep the game's facts in one place so the agent stops hallucinating lore

## Origin story

Long projects rot when facts live in chat history. The game bible is the memory.

## Original terminology

- "game bible", "write it down"

## Expected behavior

Maintains a GAME_BIBLE.md with decisions, controls, systems, and change reasons.

## Workflow

- Create or update GAME_BIBLE.md with design pillars, controls, core loop, state diagrams, data contracts, assets, level progression, known bugs and open decisions.
- Read existing documents before editing.
- Preserve settled decisions; append date and reason to changes.
- Cross-check code behavior against documented claims and update both when mismatched.
- Keep facts separate from proposals.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Existing design docs/code
- Decisions to record

## Deliverables

- Updated GAME_BIBLE.md
- Change log entries with reasons

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Doc matches current code decisions or mismatches are flagged.
- Facts separated from proposals.

## Example prompts

- `/game-bible update the design doc with the new movement rules`
- `Create GAME_BIBLE.md for this prototype.`

## Source

- [07:08](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: persistent project knowledge / game bible (`secondary-source`, tan-thariq-clip; clip index timestamp)
- [01:18:47](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=4727s) — MIST horror game segment (`chapter-verified`, xqc-8hr)
- [03:27:18](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=12438s) — Sable Ring segment (`chapter-verified`, xqc-8hr)

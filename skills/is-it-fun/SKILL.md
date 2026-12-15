---
name: is-it-fun
description: "Use when a prototype exists and the real question is whether it feels good to play/use. Trigger on \"is it fun\", \"does this feel good\", \"playtest this\", \"is this worth keeping\"."
---

# Playtest the thing and judge the actual experience

## Origin story

The only metric that matters for a toy/game prototype: does a human actually want to keep playing?

## Original terminology

- "is it fun?", "does this slap?"

## Expected behavior

Runs or scripts a playtest and gives a keep/pivot/kill call with evidence.

## When to use

A playable build exists and the decision is keep/pivot/kill.

## Workflow

1. Define the player fantasy and what "fun" means for this loop (clarity, feedback, challenge, pacing).
2. Run/play the build using available tools; if you cannot run it, do a static review and label it non-playtest.
3. Test the first 30 seconds, failure/retry loop, and one success path.
4. Record friction: confusion, dead time, unfairness, missing feedback, bugs.
5. Propose the smallest change that would improve feel most.
6. Give a keep/pivot/kill recommendation with evidence.

## Required inputs

- Playable build
- Core loop definition

## Deliverables

- Playtest notes
- Friction list
- Keep/pivot/kill recommendation

## Failure handling

- If cannot run, be explicit and give a manual playtest script.
- If build is broken, route to go-agane/fix first.

## Verification

- At least one real run or explicit blocked reason.
- Recommendation tied to observed behavior.

## Example prompts

- `/is-it-fun play this and tell me if the drift feels good`
- `Is this prototype worth iterating on?`

## Source

- [09:44](https://x.com/alexmichael/status/2132289701050532012) — "Is it fun?" evaluation advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)
- [07:57:32](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=28652s) — The Last Drive improvement / fun-focused iteration segment. (`chapter-verified`, xqc-8hr)

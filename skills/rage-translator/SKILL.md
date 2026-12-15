---
name: rage-translator
description: Use when a messy, emotional, slang-heavy or voice-transcribed prompt needs conversion into actionable specifications.
---

# Turn a feral rant into an executable spec

## Origin story

Take the all-caps feral request and turn it into something an engineer (or agent) can execute.

## Original terminology

- "BRO JUST MAKE IT WORK", rant -> spec

## Expected behavior

Preserves intent, extracts constraints/acceptance criteria, labels assumptions.

## Workflow

- Preserve the actual intent and emotional priorities without repeating abuse.
- Extract objective, context, constraints, inputs, outputs and definition of done.
- Mark unknowns as assumptions rather than inventing requirements.
- Translate vague adjectives such as 'faster' into candidate metrics for confirmation.
- Produce a concise execution brief then perform requested work if authorized.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Raw messy prompt/rant
- Any hard constraints (deadline, stack, files)

## Deliverables

- Structured brief
- Acceptance criteria
- Assumptions/unknowns

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Brief contains objective, constraints, and done criteria.
- Unknowns are labeled, not guessed.

## Example prompts

- `/rage-translator BRO THIS MENU IS TRASH FIX IT NOW`
- `Turn this rant into an implementation brief.`

## Source

- [13:30](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=810s) — Translating informal requests into domain instructions (`chapter-verified`, berman-breakdown)
- [03:55](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: convert expressive requests into technical briefs (`secondary-source`, tan-thariq-clip; clip index timestamp)
- [04:22:20](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=15740s) — The Last Drive prompt segment (`chapter-verified`, xqc-8hr)

---
name: five-prototypes
description: Use when the user asks for several quick prototypes before choosing an architecture or feature direction.
---

# Make a few cheap versions before marrying one

## Origin story

When direction is fuzzy, make a few cheap attempts instead of overcommitting to one.

## Original terminology

- "five prototypes", "give me options"

## Expected behavior

Builds small comparable prototypes against the same scenario and picks a winner.

## Workflow

- Define one shared acceptance scenario and a fixed budget per prototype.
- Build up to five materially different minimal approaches, not cosmetic variants.
- Keep dependencies isolated and compare implementation effort, correctness, speed, UX and maintenance.
- Run the same tests for each.
- Select a winner using reported measurements and explain discarded alternatives; never claim all five are complete if time ran out.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Problem statement
- Fixed evaluation scenario
- Budget per prototype

## Deliverables

- Up to 5 prototypes/options
- Comparison table/notes
- Recommendation

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Same scenario used for each option.
- Tradeoffs and winner evidence reported.

## Example prompts

- `/five-prototypes give me 3 combat loop options and compare them`
- `Prototype a few approaches before we commit.`

## Source

- [08:04](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: compare inexpensive playable experiments (`secondary-source`, tan-thariq-clip; clip index timestamp)
- [24:25](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=1465s) — Game brainstorming segment (`chapter-verified`, xqc-8hr)

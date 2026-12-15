---
name: mega-cook
description: Use when a user asks an agent to build a feature end-to-end and keep improving until acceptance tests pass.
---

# Push past the first draft until the thing actually works

## Origin story

The 'keep cooking' moment after the first draft lands. The prototype exists; now push it until the acceptance checks actually pass.

## Original terminology

- "mega cook", "keep going", "don't stop"

## Expected behavior

Runs an implementation/test/fix loop with a budget and reports evidence, not vibes.

## Workflow

- Confirm observable acceptance criteria and a time or token budget.
- Inspect the repository and reproduce the current behavior.
- Implement the smallest vertical slice.
- Run relevant tests, linters and a manual smoke test.
- Compare results to acceptance criteria.
- If any fail, fix and repeat within budget.
- Stop and report evidence, remaining gaps and exact commands; never claim tests passed when not run.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Acceptance criteria / definition of done
- Test/build commands or how to run the project
- Budget (time/iterations)

## Deliverables

- Working increment
- Test/build results
- Remaining gaps

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Relevant tests/build pass or failures are reported with evidence.
- The requested behavior is observable.

## Example prompts

- `/mega-cook build the save system end-to-end, keep going until tests pass`
- `Use mega-cook to finish this feature and show test evidence.`

## Source

- [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) — "Mega cook" / push beyond the initial implementation (`chapter-verified`, berman-breakdown)
- [05:17:43](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=19063s) — Board Man iteration in the long stream (`chapter-verified`, xqc-8hr)

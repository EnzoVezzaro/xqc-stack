---
name: never-again
description: Use after repeated user feedback or recurring bugs to capture stable guardrails for future agent sessions.
---

# Turn a repeated screwup into a rule

## Origin story

After the second same mistake, it becomes a rule.

## Original terminology

- "never again", "stop doing this"

## Expected behavior

Writes a scoped guardrail/instruction and a verification checkpoint.

## Workflow

- Identify repeated mistakes with concrete examples.
- Distinguish user preference from a universal rule and avoid storing secrets or sensitive information.
- Write short actionable guardrails to the repository's appropriate AGENTS.md or project instructions, scoped to relevant files.
- Add a verification checkpoint so the mistake is caught.
- Seek confirmation before turning one-off remarks into permanent constraints.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Repeated mistake examples
- Where rule should live

## Deliverables

- Scoped guardrail/rule
- Verification checkpoint

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Rule is written to the right file/scope.
- A check exists to catch recurrence.

## Example prompts

- `/never-again stop using force push in this repo`
- `Turn this repeated correction into a project rule.`

## Source

- [08:58](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: turn recurring corrections into reusable skills (`secondary-source`, tan-thariq-clip; clip index timestamp)

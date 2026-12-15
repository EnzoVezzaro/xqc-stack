---
name: mega-cook
description: Use when a user asks an agent to build a feature end-to-end and keep improving until acceptance tests pass.
---

# Iterative implementation loop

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

---
name: go-agane
description: Use when an implementation, tool call or build repeatedly fails and needs a different approach.
---

# Recover from failed attempts

## Workflow

- Capture exact failing command, exit status and logs.
- Classify failure: environment, dependency, syntax, test, permissions or wrong assumption.
- Try a minimal fix once; if it fails, change strategy based on evidence instead of repeating the same call.
- Bound retries to three per failure class.
- Preserve logs, avoid destructive cleanup and clearly state unresolved blockers.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

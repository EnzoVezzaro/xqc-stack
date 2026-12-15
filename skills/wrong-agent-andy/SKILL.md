---
name: wrong-agent-andy
description: Use when commands seem to target the wrong project, branch, machine, tool or coding agent.
---

# Environment and harness sanity check

## Workflow

- Before expensive work, identify the current working directory, repository root, branch, runtime versions, permissions, available tools and intended environment.
- Compare with the user's target.
- If mismatched, stop before writes and explain the discrepancy.
- Never copy secrets into logs.
- Recheck target before commits, deployments or destructive operations and report verified identity.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

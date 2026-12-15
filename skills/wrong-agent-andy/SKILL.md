---
name: wrong-agent-andy
description: Use when commands seem to target the wrong project, branch, machine, tool or coding agent.
---

# Check you are yelling at the right agent/repo/branch

## Origin story

The moment you realize the command is hitting the wrong place/person/agent. Classic ops faceplant prevention.

## Original terminology

- "wrong agent", "wrong window", "Andy..."

## Expected behavior

Verifies cwd/repo/branch/tool/harness before risky work and stops on mismatch.

## Workflow

- Before expensive work, identify the current working directory, repository root, branch, runtime versions, permissions, available tools and intended environment.
- Compare with the user's target.
- If mismatched, stop before writes and explain the discrepancy.
- Never copy secrets into logs.
- Recheck target before commits, deployments or destructive operations and report verified identity.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Intended repo/branch/environment
- Command/tool that looked wrong

## Deliverables

- Verified environment identity
- Mismatch report or all-clear

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- pwd/repo/branch/tooling checked before risky actions.
- No writes performed in wrong target.

## Example prompts

- `/wrong-agent-andy confirm we are in the right repo and branch before editing`
- `Check whether this command is hitting the wrong environment.`

## Source

- [06:49](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=409s) — Wrong agent / wrong environment moment (`chapter-verified`, berman-breakdown)

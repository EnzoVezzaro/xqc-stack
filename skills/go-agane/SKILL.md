---
name: go-agane
description: Use when an implementation, tool call or build repeatedly fails and needs a different approach.
---

# When it fails, do not just retry the same thing harder

## Origin story

The retry loop, but with learning. If it failed, change something.

## Original terminology

- "go agane", "run it back"

## Expected behavior

Captures failure evidence, classifies it, changes strategy, and bounds retries.

## Workflow

- Capture exact failing command, exit status and logs.
- Classify failure: environment, dependency, syntax, test, permissions or wrong assumption.
- Try a minimal fix once; if it fails, change strategy based on evidence instead of repeating the same call.
- Bound retries to three per failure class.
- Preserve logs, avoid destructive cleanup and clearly state unresolved blockers.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- Failing command/log
- What was already tried

## Deliverables

- Failure classification
- New strategy attempted
- Remaining blocker if any

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Original failure reproduced or evidenced.
- New attempt is materially different and result recorded.

## Example prompts

- `/go-agane this build failed twice, change strategy`
- `Run it back but diagnose the failure first.`

## Source

- [04:26:05](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=15965s) — Testing and iteration segment (`chapter-verified`, xqc-8hr)
- [05:08:51](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=18531s) — Game testing / retry loop segment (`chapter-verified`, xqc-8hr)

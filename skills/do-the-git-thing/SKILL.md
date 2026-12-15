---
name: do-the-git-thing
description: Use when an agent needs to inspect, commit, branch or prepare a pull request in a repository.
---

# Checkpoint the work before chaos wins

## Origin story

The stream-to-repo bridge: turn chaos into checkpoints before it evaporates.

## Original terminology

- "do the git thing", "commit this"

## Expected behavior

Inspects git state, makes safe focused commits/PR prep, never force-pushes by default.

## Workflow

- Inspect git status, current branch, remotes and existing changes before mutations.
- Never discard user work, force-push or rewrite history without permission.
- Create focused branches and small commits only after reviewing diffs for secrets and unrelated changes.
- Run tests before PR submission.
- Include scope, tests, risks and rollback details.
- If no Git tool is available, provide exact commands and say no commit was made.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

## Required inputs

- What to include/exclude
- Commit/PR intent
- Permission for remote actions

## Deliverables

- Diff summary
- Commit/PR or exact blocked reason
- Test/status evidence

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- `git status`/diff reviewed; tests or explicit no-test reason reported.
- No destructive git command used without permission.

## Example prompts

- `/do-the-git-thing commit these changes safely and prepare a PR`
- `Inspect git state and make a clean commit.`

## Source

- [12:23](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=743s) — "Do the git thing" / version control moment (`chapter-verified`, berman-breakdown)

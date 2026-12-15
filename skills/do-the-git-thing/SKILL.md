---
name: do-the-git-thing
description: Use when an agent needs to inspect, commit, branch or prepare a pull request in a repository.
---

# Safe Git workflow

## Workflow

- Inspect git status, current branch, remotes and existing changes before mutations.
- Never discard user work, force-push or rewrite history without permission.
- Create focused branches and small commits only after reviewing diffs for secrets and unrelated changes.
- Run tests before PR submission.
- Include scope, tests, risks and rollback details.
- If no Git tool is available, provide exact commands and say no commit was made.

## Final response

Summarize the actual changes, verification performed, unresolved risks, and next concrete action. Never imply tools, experiments, or delegations happened unless evidence exists.

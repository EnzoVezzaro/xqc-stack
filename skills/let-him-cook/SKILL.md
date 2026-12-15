---
name: let-him-cook
description: Default xQc Stack entry point for substantial coding tasks, games, prototypes, debugging, performance, design or agent workflows. Trigger when the user says "let him cook", "cook this", "use xqc-stack", or explicitly invokes the skill. Select only relevant companion skills, perform the work with available tools, test it and report evidence. Do not trigger for ordinary questions.
---

# The entry point: pick the right xQc skill and make it real

This is the **one entry point**. Take the user's objective from request to verifiable result. The humor belongs in headings, not in fabricated claims.

## Origin story

The big green button. One entry point that routes to the right xQc skill instead of making you memorize the whole menu.

## Original terminology

- "let him cook", "cook this"

## Expected behavior

Classifies the request, picks relevant skills, executes with evidence, reports what was/wasn't verified.

## 1. Spawn check

- Confirm the project directory, repo, current branch, existing user changes, available tools and permissions. Use `wrong-agent-andy` only when environment uncertainty materially threatens work.
- Identify user goal, constraints, definition of done, and whether the task is safe to execute.
- Read `references/playbooks.md` for the routing matrix and checkpoints. If it is unavailable, continue from this skill without pretending to have read it.

## 2. Pick a playbook

- New feature / complete implementation: `mega-cook`.
- Parallel independent tasks: `swarm-it` only when the harness actually supports independent agents.
- Ambiguous or expressive prompt: `rage-translator`, then execute the resulting brief.
- Slowness: `10x-it`. Bugs: `go-agane`. UI reference: `make-it-look-like-this`.
- Game design: `find-the-fun`; real gameplay testing: `play-your-game`; continuity: `game-bible`; video reference: `watch-me-do-it`; debugging controls: `f5-debug-menu`.
- Alternatives: `five-prototypes`. Repeated feedback: `never-again`. Git handoff: `do-the-git-thing`.

Read the companion `SKILL.md` if discoverable. If the harness cannot invoke other skills directly, perform the equivalent documented steps yourself. **Never claim a companion skill or subagent ran unless it actually did.**

## 3. Cook

1. Plan the smallest usable implementation and relevant acceptance checks.
2. Preserve unrelated changes. Prefer narrow changes over a rewrite.
3. Implement, run real checks and fix observed failures within a clear budget.
4. For UI, games or video-dependent changes, verify visually or interactively only if the harness actually provides those tools.
5. Do not create PRs, deploy, delete user work or spend money unless the request authorizes those actions.

## 4. The plate

Report: **Shipped** (files/behavior), **Proof** (commands run and outcomes), **Not tested** (and why), **Next move**. No fake green checkmarks, fake worker counts, or "10x" claims without baseline measurements.

## Example prompts

- "Let him cook: build a playable platformer with a restart loop and smoke tests."
- "Use let-him-cook to investigate this FPS regression and prove the fix."
- "Cook this UI to match the supplied reference, then show me screenshots."

## Required inputs

- User objective
- Constraints/definition of done

## Deliverables

- Routed plan + executed work
- Evidence report

## Failure handling

- If required tools/context are missing, say exactly what is missing and stop at the last verified step.
- If the request is unsafe/destructive, require confirmation before risky actions.

## Verification

- Selected skills match task.
- Final report separates done vs not tested.

## Source

- [00:00](https://www.youtube.com/watch?v=I_DQY3v5Hfo) — Matthew Berman breakdown of the xQc coding/agent workflow that inspired this stack (`chapter-verified`, berman-breakdown)

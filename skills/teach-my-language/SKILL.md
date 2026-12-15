---
name: teach-my-language
description: "Use when the user has personal shorthand, nicknames, or custom commands (\"go agane\", \"do the git thing\") that should map to concrete actions. Trigger on \"teach my language\", \"when I say X do Y\", or recurring custom phrases."
---

# Teach the agent your custom commands and vocabulary

## Origin story

xQc-style custom shorthand ("go agane", "do the git thing") only works when the agent learns the mapping.

## Original terminology

- custom slang/commands

## Expected behavior

Creates a durable mapping from your phrase to a concrete action, with an example and scope.

## When to use

A user uses stable personal vocabulary that the agent must interpret consistently.

## Workflow

1. Capture the phrase, intended meaning, required action, and any constraints/examples.
2. Check for conflicts with existing commands or skills.
3. Write a concise mapping in the appropriate project instructions/skill/rule file (AGENTS.md, skill, or command) scoped to the project.
4. Add an example invocation and an expected behavior note.
5. Test by restating the phrase and confirming the mapped behavior is unambiguous.
6. Do not store secrets or one-off emotional outbursts as permanent rules unless asked.

## Required inputs

- Phrase/shorthand
- Intended action
- Scope (user/project)

## Deliverables

- Durable instruction/skill mapping
- Example and verification note

## Failure handling

- If meaning is ambiguous, ask for one clarifying example before saving.
- If it conflicts with an existing command, rename or namespace it.

## Verification

- The mapping is written to a discoverable file.
- A dry-run interpretation matches the intended action.

## Example prompts

- `/teach-my-language when I say "ship it" run tests, commit, and open a PR`
- `Map "cook harder" to mega-cook with a 3-iteration budget.`

## Source

- [08:05](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=485s) — Teaching agents custom language/commands. (`chapter-verified`, berman-breakdown)
- [03:29](https://x.com/alexmichael/status/2132289701050532012) — Teach-me-the-words / vocabulary advice in the prompting lesson clip (timestamp per clip index provided by user). (`secondary-source`, tan-thariq-clip)

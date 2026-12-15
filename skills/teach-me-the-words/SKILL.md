---
name: teach-me-the-words
description: "Use when the user is working in an unfamiliar domain (game dev, Unreal, shaders) and needs the right terms to prompt effectively. Trigger on \"teach me the words\", \"what is this called\", \"explain the terms\"."
---

# Learn the domain vocabulary before prompting deep

## Origin story

Half of prompting is knowing the name of the thing you want. Learn the domain nouns.

## Original terminology

- "what is that called", "teach me the words"

## Expected behavior

Maps informal descriptions to correct domain terms and gives a usable prompt.

## When to use

Miscommunication comes from missing domain vocabulary.

## Workflow

1. Identify the domain and the specific object/action the user means.
2. Give the correct term, a plain-language meaning, and one concrete example in context.
3. Map the user's informal phrase to the domain term ("the bouncy thing" -> physics constraint/restitution).
4. Provide a ready-to-use prompt using the correct term.
5. Keep a small glossary if the session will continue.
6. Do not invent engine APIs; verify names against docs/code when possible.

## Required inputs

- Informal description
- Domain/engine

## Deliverables

- Term mapping
- Example prompt
- Mini glossary

## Failure handling

- If term is engine-version-specific, note the version.
- If unsure, give 2 candidates and how to tell them apart.

## Verification

- User can restate request with correct term.
- Prompt using the term produces the intended change.

## Example prompts

- `/teach-me-the-words what do you call the thing that makes the car slide in Unreal?`
- `Translate my noob words into game dev terms.`

## Source

- [03:29](https://x.com/alexmichael/status/2132289701050532012) — Learn the vocabulary advice (clip timestamp index provided by user). (`secondary-source`, tan-thariq-clip)

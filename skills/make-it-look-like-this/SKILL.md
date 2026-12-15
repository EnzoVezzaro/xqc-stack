---
name: make-it-look-like-this
description: "Use when the user provides a screenshot/image/reference and wants the UI or game look to match its vibe/layout. Trigger on \"make it look like this\", \"match this\", \"use this reference\"."
---

# Point at a reference and turn it into implementation

## Origin story

Pointing at a reference and saying "like this" is a real design input, if you translate it into concrete properties.

## Original terminology

- "make it look like this", "like that"

## Expected behavior

Extracts visual properties from reference and implements them without copying protected assets.

## When to use

A visual reference exists and the task is to implement or restyle toward it.

## Workflow

1. Inspect the reference and extract concrete properties: layout, spacing, type scale, color, motion, hierarchy.
2. State what can be matched (structure/style) vs what must not be copied (proprietary assets/branding).
3. Map reference properties to tokens/components in the codebase.
4. Implement smallest visible slice first, then iterate.
5. Compare before/after screenshots when browser/tooling is available.
6. List matched elements and remaining gaps.

## Required inputs

- Reference image/screenshot/URL
- Target surface
- Constraints

## Deliverables

- Implementation changes
- Comparison notes/screenshots

## Failure handling

- If no screenshot tooling, describe expected visual delta and how to verify manually.
- If reference is inaccessible, ask user to paste image.

## Verification

- Side-by-side comparison shows intended properties.
- Accessibility/contrast not regressed.

## Example prompts

- `/make-it-look-like-this match this HUD layout`
- `Use this screenshot as the visual target for the menu.`

## Source

- [00:30](https://x.com/alexmichael/status/2132289701050532012) — Prompting lesson: reference-driven design and graphics terminology (`secondary-source`, tan-thariq-clip; clip index timestamp)

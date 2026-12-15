---
name: environment-check
description: "Use before starting a game/dev session to verify the engine, SDKs, build tools, and project open correctly. Trigger on \"environment check\", \"setup unreal\", \"can we build this\", \"why won't this open\"."
---

# Make sure the engine, tools, and build actually work before cooking

## Origin story

Before cooking, make sure the kitchen is plugged in. Unreal/project setup pain is real.

## Original terminology

- "set it up", "why won't it open", "Unreal is broken"

## Expected behavior

Verifies toolchain/project opens/builds before feature work; reports exact blockers.

## When to use

Starting work in an unfamiliar or fragile game/tooling environment.

## Workflow

1. Identify required toolchain (engine version, SDK, package manager, runtime).
2. Check versions, paths, and that the project opens/builds with a minimal command.
3. Run a smallest-possible smoke build/launch; capture errors.
4. Fix environment issues before feature work; do not mask them with code changes.
5. Record the working commands and versions in docs or the task report.
6. If blocked by missing installs/permissions, report exact blocker.

## Required inputs

- Project path
- Expected engine/tool versions

## Deliverables

- Verified environment report
- Working build/run commands

## Failure handling

- If install requires admin/paid access, stop and report.
- If version mismatch, document and propose compatible version.

## Verification

- Project opens/builds.
- Smoke run completes.

## Example prompts

- `/environment-check verify Unreal Engine project opens and builds`
- `Check this Unity repo before we start changing gameplay.`

## Source

- [12:55](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=775s) — Unreal Engine setup chapter. (`chapter-verified`, xqc-8hr)

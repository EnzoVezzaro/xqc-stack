# Research index

This folder keeps the source trail for `xqc-stack`.

## What's here

- `sources.json` — machine-readable source records per skill (video, timestamp, URL, verification state).
- `timeline.json` — the Berman-breakdown chapter sequence used as the main collection order.
- `coverage.md` — what was verified, what was inferred from chapter/index metadata, and what is still unverified.

## Verification states

- `chapter-verified` — timestamp comes from a published chapter/index or official video chapter marker.
- `secondary-source` — timestamp comes from a secondary clip/index (e.g. the X clip timestamp list supplied in the task).
- `transcript-verified` — backed by an actual transcript/captions we inspected.
- `footage-verified` — backed by direct footage inspection.
- `original-extension` — project-original skill/behavior, not a direct xQc command.
- `unverified` — not verified.

## Honesty rule

We do **not** claim to have watched every minute of the 8-hour stream. Chapter/index timestamps are labeled as such. If a skill is an original project wrapper, it says so.

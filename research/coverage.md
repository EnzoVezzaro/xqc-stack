# Coverage

## Verified in this environment

| Source | What we could verify | Status |
|---|---|---|
| Matthew Berman — "What xQc Gets Right About AI" (`I_DQY3v5Hfo`) | Video ID, title, public URL, chapter timestamps provided by the user/request and used as timeline anchors. | chapter-verified |
| xQc Gaming 8-hour upload (`9Ua34HrWjXc`) | Video ID/URL and chapter anchors provided by the user/request. Used as long-stream context anchors. | chapter-verified |
| Ridge Rush segment (`vvG8t6-NLt0`) | Video ID/URL exists as a source reference; no transcript/footage inspection performed here. | secondary-source/unverified detail |
| Lauren Tan / Thariq prompting lesson clip (`https://x.com/alexmichael/status/2132289701050532012`) | Clip URL and timestamp index were provided in the task; used as secondary source anchors. | secondary-source |

## Not verified

- Full transcripts for the 8-hour stream.
- Exact in-footage quote timestamps for every mapped skill.
- Direct footage inspection of every segment inside `9Ua34HrWjXc` and `vvG8t6-NLt0`.
- Any claim that xQc used these exact skill names/commands.

## How to read the mappings

- **Skill names are project names.** They are inspired by moments/techniques, not official xQc commands unless explicitly noted.
- **Berman timeline is the primary order** because it gives a compact, public chaptered sequence.
- **Long-stream chapters** are attached where they provide useful context (setup, testing, motion reference, narration, iteration).
- **Clip-index timestamps** are marked `secondary-source` because they came from the task's clip index, not from a transcript we parsed in this environment.

## Coverage summary

- Skills in repo: 34 (including `swarm-it` backward-compat alias and `let-him-cook` entry point).
- Berman-sequence skills covered: 15/15.
- Prompting-lesson skills covered: 15/15 (some overlap with Berman sequence by design, mapped to same skill IDs where appropriate).
- Original extensions / compatibility skills: `let-him-cook` (orchestrator), `swarm-it` (alias of `swarm`).

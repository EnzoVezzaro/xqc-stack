# Playbook routing and proof

Read only the rows related to the user's task. These are **routing recommendations**, not evidence that the video contains every named workflow.

| Signal | Companion skill | Minimum proof |
|---|---|---|
| Build end-to-end | mega-cook | Feature runs and relevant tests pass |
| Split into workers | swarm-it | Tool supports real workers; integrated results tested |
| Vague chaotic request | rage-translator | Written acceptance criteria accepted or labelled assumptions |
| 10x, speed, latency, FPS | 10x-it | Baseline and comparable after measurement |
| Prototype game loop | find-the-fun | Playable loop, controls, test notes |
| Test game interactions | play-your-game | Observed input-to-state results or explicit limitation |
| Long game project | game-bible | Current, accurate GAME_BIBLE.md |
| Source control | do-the-git-thing | Diff/commit/branch evidence |
| Repeated failure | go-agane | Reproduction, failure class, changed strategy |
| Design screenshot | make-it-look-like-this | Render comparison or explicit inability |
| Gameplay footage | watch-me-do-it | Timestamped observations, assumptions |
| Tuning overlay | f5-debug-menu | Toggle, reset and production gating tested |
| Recurring corrections | never-again | Guardrail plus test/lint where possible |
| Competing architectures | five-prototypes | Same acceptance test against alternatives |
| Wrong environment suspicion | wrong-agent-andy | Verified cwd/repo/branch/harness before writes |

## Dependency policy

Load only needed skills; this is not an instruction to run all skills. Prefer deterministic checks to model consensus. Agent fan-out must be bounded by explicit budget and real tool availability. Reassess when failed evidence contradicts the plan.

## Example invocation by harness

- Claude Code (manual skill install): \`/let-him-cook build a game with a retry loop\`
- Claude Code plugin install: \`/xqc-stack:let-him-cook build a game with a retry loop\`
- Codex: \`$let-him-cook build a game with a retry loop\`
- Cursor: choose \`/let-him-cook\` from skills when available or ask \`Use the let-him-cook skill ...\`
- OpenCode: \`Use the let-him-cook skill to build a game with a retry loop\`
- Gemini CLI: \`Use the let-him-cook skill to build a game with a retry loop\`

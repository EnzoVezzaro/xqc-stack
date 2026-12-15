# Playbook routing and proof

Read only the rows related to the user's task. These are **routing recommendations**, not evidence that xQc used these exact command names.

| Signal | Companion skill | Minimum proof |
|---|---|---|
| Vague idea, "make a game/app" | first-prompt | Runnable prototype or smallest runnable slice + run command |
| Build end-to-end | mega-cook | Feature runs and relevant tests pass |
| Split into workers | swarm / swarm-it | Tool supports real workers; integrated results tested |
| User says "scratch that" / retracts | scratch-that | Retracted part removed; kept behavior still works |
| Wants measurable improvement | 10x-it | Baseline and comparable after measurement |
| Needs real gameplay testing | play-your-game | Observed input-to-state results or explicit limitation |
| Wrong env/branch/agent suspicion | wrong-agent-andy | Verified cwd/repo/branch/harness before writes |
| Custom slang/command mapping | teach-my-language | Mapping written with example + scope |
| Too many agents / token burn | token-andy | Capped count/model choice with rationale |
| Big backlog, explicit max parallelism | zerg-mode | Bounded waves + scoreboard + integration checks |
| Prototype game loop / "find the fun" | find-the-fun | Playable loop, controls, test notes |
| Git/checkpoint/PR | do-the-git-thing | Diff/commit/branch evidence |
| Messy rant / voice prompt | rage-translator or raw-prompt | Structured brief + assumptions labeled |
| Video/clip/act-out reference | watch-me-do-it / irl-motion-capture | Timestamped observations + assumptions |
| Visual reference UI | make-it-look-like-this | Reference properties mapped + visual/manual verification |
| Keep iterating against target | persistent-mode | Iteration log against fixed criteria |
| Pick art/style direction | style-andy | Chosen style + mini style guide + pilot |
| Mechanics before polish | gameplay-first | Greybox loop playable before art pass |
| Missing domain vocabulary | teach-me-the-words | Term mapping + usable prompt |
| Small/coupled task, swarm temptation | dont-swarm-everything | Sequential decision with rationale |
| Needs live tuning controls | f5-debug-menu | Toggle/reset works; dev-gated |
| Long game continuity | game-bible | Updated GAME_BIBLE.md with decisions |
| Compare options quickly | five-prototypes | Same scenario across options + winner evidence |
| Recurring correction | never-again | Scoped guardrail + verification checkpoint |
| "Is this fun?" / playtest judgment | is-it-fun | Real run or explicit blocked playtest + keep/pivot/kill |
| Foot pedal / hotkey / hands-free | pedal-to-prompt | Safe mapping + disable path tested |
| Engine/toolchain setup | environment-check | Build/launch smoke check or exact blocker |
| Narration/announcer | narration-andy | Trigger map + cooldown/priority behavior tested |
| Repeated failure | go-agane | Reproduction, failure class, changed strategy |

## Dependency policy

Load only needed skills; this is not an instruction to run all skills. Prefer deterministic checks to model consensus. Agent fan-out must be bounded by explicit budget and real tool availability. Reassess when failed evidence contradicts the plan.

## Example invocation by harness

- Claude Code plugin: `/xqc-stack:let-him-cook build a game with a retry loop`
- Claude Code/manual: `/let-him-cook build a game with a retry loop`
- Codex: `$let-him-cook build a game with a retry loop`
- Cursor: `/let-him-cook ...` or ask "Use the let-him-cook skill ..."
- OpenCode/Gemini CLI: `Use the let-him-cook skill to ...`

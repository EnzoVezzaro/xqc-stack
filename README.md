<p align="center">
  <img src="./docs/assets/banner.png" width="100%" alt="xQc Stack — Let Him Cook" />
</p>

# xQc Stack

chat, i made the agents cook.

xQc tried to AI-code games, invented his own vocabulary, spawned too many agents, and at one point physically demonstrated a move so the model would get it. Somehow, inside all that chaos, there were real workflows.

So this repo turns those moments into installable Agent Skills. Funny names. Actual instructions. Receipts where we have them.

[![Validate Skills](https://github.com/EnzoVezzaro/xqc-stack/actions/workflows/checks.yml/badge.svg)](https://github.com/EnzoVezzaro/xqc-stack/actions/workflows/checks.yml) · [Landing page](https://enzovezzaro.github.io/xqc-stack/) · [Research index](research/) · [Skills](skills/)

> **Unofficial fan project.** Not affiliated with or endorsed by xQc, Anthropic, OpenAI, Google, or anyone else who owns the platforms/models mentioned here. We borrowed the energy, not the copyright.

## The video that started this

| Source | Link | What it is |
|---|---|---|
| [![Matthew Berman](https://i.ytimg.com/vi/I_DQY3v5Hfo/hqdefault.jpg)](https://www.youtube.com/watch?v=I_DQY3v5Hfo) | [What xQc Gets Right About AI](https://www.youtube.com/watch?v=I_DQY3v5Hfo) | The Matthew Berman breakdown that sparked this repo. Primary timeline source. |
| [![xQc 8hr](https://i.ytimg.com/vi/9Ua34HrWjXc/hqdefault.jpg)](https://www.youtube.com/watch?v=9Ua34HrWjXc) | [xQc Vibe Coded 9 GAMES in Unreal Engine 5](https://www.youtube.com/watch?v=9Ua34HrWjXc) | The long official upload. Used for chapter anchors and context. |
| [![Ridge Rush](https://i.ytimg.com/vi/vvG8t6-NLt0/hqdefault.jpg)](https://www.youtube.com/watch?v=vvG8t6-NLt0) | [xQc Tries to Make an AI Racing Game Fun](https://www.youtube.com/watch?v=vvG8t6-NLt0) | The "make it fun" segment. |

Also used: [Lauren Tan + Thariq prompting lesson clip/index](https://x.com/alexmichael/status/2132289701050532012) (secondary timestamp source, credited in skill files).

## Install

No clone needed. Pick your harness.

### Claude Code
```text
/plugin marketplace add EnzoVezzaro/xqc-stack
/plugin install xqc-stack@xqc-stack
```
Plugin install namespacing: `/xqc-stack:let-him-cook ...`

### Codex
```bash
codex plugin marketplace add EnzoVezzaro/xqc-stack
codex plugin add xqc-stack@xqc-stack
```

### Gemini CLI
```bash
gemini extensions install https://github.com/EnzoVezzaro/xqc-stack
```

### OpenCode / Cursor / any Agent Skills harness
```bash
npx skills add EnzoVezzaro/xqc-stack -g
```
If it asks, name the harness: `-a opencode`, `-a cursor`, `-a claude-code`, `-a codex`.

## How to invoke let-him-cook

`let-him-cook` is the front door. It picks the right smaller skill(s), does the work, and reports what actually happened.

```text
/xqc-stack:let-him-cook build a playable platformer and verify the restart flow   # Claude Code plugin
/let-him-cook make this car actually fun to drive                                  # Cursor / generic skill agent
$let-him-cook profile this lag and prove the fix                                   # Codex
Use the let-him-cook skill to turn this rant into a spec and implement it          # OpenCode / Gemini CLI
```

## Skills (video order, then extras)

The Berman breakdown is the main sequence. Timestamps below are chapter/index anchors, not fake "we watched every frame" claims. See [research/coverage.md](research/coverage.md).

| # | Skill | What it does | Command | Video | Original stream |
|---:|---|---|---|---|---|
| 1 | [`let-him-cook`](skills/let-him-cook/SKILL.md) | The entry point: pick the right xQc skill and make it real | `/let-him-cook` | [00:00](https://www.youtube.com/watch?v=I_DQY3v5Hfo) | - |
| 2 | [`first-prompt`](skills/first-prompt/SKILL.md) | Turn one messy idea into a playable prototype | `/first-prompt` | [00:58](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=58s) | [29:33](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=1773s) |
| 3 | [`swarm`](skills/swarm/SKILL.md) | Split work across parallel agents without chaos | `/swarm` | [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) | [06:25:37](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=23137s) |
| 4 | [`mega-cook`](skills/mega-cook/SKILL.md) | Push past the first draft until the thing actually works | `/mega-cook` | [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) | - |
| 5 | [`scratch-that`](skills/scratch-that/SKILL.md) | Handle mid-prompt corrections without losing the good work | `/scratch-that` | [03:37](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=217s) | - |
| 6 | [`10x-it`](skills/10x-it/SKILL.md) | Make it measurably better, not vaguely better | `/10x-it` | [04:17](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=257s) | - |
| 7 | [`play-your-game`](skills/play-your-game/SKILL.md) | Actually launch the game and play the damn thing | `/play-your-game` | [04:49](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=289s) | - |
| 8 | [`wrong-agent-andy`](skills/wrong-agent-andy/SKILL.md) | Check you are yelling at the right agent/repo/branch | `/wrong-agent-andy` | [06:49](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=409s) | - |
| 9 | [`teach-my-language`](skills/teach-my-language/SKILL.md) | Teach the agent your custom commands and vocabulary | `/teach-my-language` | [08:05](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=485s) | - |
| 10 | [`token-andy`](skills/token-andy/SKILL.md) | Control swarm size and token burn | `/token-andy` | [09:09](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=549s) | - |
| 11 | [`zerg-mode`](skills/zerg-mode/SKILL.md) | Bounded large-scale agent orchestration | `/zerg-mode` | [10:28](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=628s) | - |
| 12 | [`find-the-fun`](skills/find-the-fun/SKILL.md) | Prototype the fun part before the pretty part | `/find-the-fun` | [11:06](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=666s) | - |
| 13 | [`do-the-git-thing`](skills/do-the-git-thing/SKILL.md) | Checkpoint the work before chaos wins | `/do-the-git-thing` | [12:23](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=743s) | - |
| 14 | [`rage-translator`](skills/rage-translator/SKILL.md) | Turn a feral rant into an executable spec | `/rage-translator` | [13:30](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=810s) | - |
| 15 | [`watch-me-do-it`](skills/watch-me-do-it/SKILL.md) | Show the move; make the agent understand the move | `/watch-me-do-it` | [15:04](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=904s) | - |
| 16 | [`irl-motion-capture`](skills/irl-motion-capture/SKILL.md) | Turn real-world movement into animation/game requirements | `/irl-motion-capture` | [15:04](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=904s) | [05:54:54](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=21294s) |
| 17 | [`make-it-look-like-this`](skills/make-it-look-like-this/SKILL.md) | Point at a reference and turn it into implementation | `/make-it-look-like-this` | [00:30](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 18 | [`persistent-mode`](skills/persistent-mode/SKILL.md) | Keep iterating against the same target until it lands | `/persistent-mode` | [01:00](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 19 | [`style-andy`](skills/style-andy/SKILL.md) | Pick an achievable art/style direction and stick to it | `/style-andy` | [01:26](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 20 | [`gameplay-first`](skills/gameplay-first/SKILL.md) | Make it playable before making it pretty | `/gameplay-first` | [02:57](https://x.com/alexmichael/status/2132289701050532012) clip | [02:54:24](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=10464s) |
| 21 | [`teach-me-the-words`](skills/teach-me-the-words/SKILL.md) | Learn the domain vocabulary before prompting deep | `/teach-me-the-words` | [03:29](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 22 | [`dont-swarm-everything`](skills/dont-swarm-everything/SKILL.md) | Know when not to parallelize | `/dont-swarm-everything` | [04:25](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 23 | [`raw-prompt`](skills/raw-prompt/SKILL.md) | Preserve the raw messy prompt, then structure it | `/raw-prompt` | [04:55](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 24 | [`f5-debug-menu`](skills/f5-debug-menu/SKILL.md) | Give yourself a tuning panel instead of guessing values | `/f5-debug-menu` | [05:51](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 25 | [`game-bible`](skills/game-bible/SKILL.md) | Keep the game's facts in one place so the agent stops hallucinating... | `/game-bible` | [07:08](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 26 | [`five-prototypes`](skills/five-prototypes/SKILL.md) | Make a few cheap versions before marrying one | `/five-prototypes` | [08:04](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 27 | [`never-again`](skills/never-again/SKILL.md) | Turn a repeated screwup into a rule | `/never-again` | [08:58](https://x.com/alexmichael/status/2132289701050532012) clip | - |
| 28 | [`is-it-fun`](skills/is-it-fun/SKILL.md) | Playtest the thing and judge the actual experience | `/is-it-fun` | [09:44](https://x.com/alexmichael/status/2132289701050532012) clip | [07:57:32](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=28652s) |
| 29 | [`pedal-to-prompt`](skills/pedal-to-prompt/SKILL.md) | Map hands-free inputs to safe prompt/command actions | `/pedal-to-prompt` | - | [00:00](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=0s) |
| 30 | [`environment-check`](skills/environment-check/SKILL.md) | Make sure the engine, tools, and build actually work before cooking | `/environment-check` | - | [12:55](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=775s) |
| 31 | [`narration-andy`](skills/narration-andy/SKILL.md) | Add or improve game narration and voice lines | `/narration-andy` | - | [08:10:34](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=29434s) |
| 32 | [`go-agane`](skills/go-agane/SKILL.md) | When it fails, do not just retry the same thing harder | `/go-agane` | - | [04:26:05](https://www.youtube.com/watch?v=9Ua34HrWjXc&t=15965s) |
| 33 | [`swarm-it`](skills/swarm-it/SKILL.md) | Parallelize safely (backward-compat alias for swarm) | `/swarm-it` | [02:11](https://www.youtube.com/watch?v=I_DQY3v5Hfo&t=131s) | - |

`swarm-it` is kept as a backward-compat alias for `swarm`. Yes, there are now more skills than before. No, you still do not need 128 agents.

## Individual skill examples

- **first-prompt**: `/first-prompt make a drifting game where the road is melting`
- **scratch-that**: `/scratch-that drop the minimap, keep the physics`
- **teach-my-language**: `/teach-my-language when I say "ship it" run tests, commit, and open a PR`
- **zerg-mode**: `/zerg-mode split these 20 fixes across agents, max 8 at a time`
- **rage-translator**: `/rage-translator BRO THIS MENU IS TRASH FIX IT NOW`
- **watch-me-do-it**: `/watch-me-do-it use this clip to spec the shove animation`
- **gameplay-first**: `/gameplay-first greybox this first, art later`
- **is-it-fun**: `/is-it-fun play this and tell me if the drift feels good`

## Supported harnesses

| Harness | Install | Invoke |
|---|---|---|
| Claude Code (plugin) | `/plugin marketplace add ...` / `/plugin install ...` | `/xqc-stack:let-him-cook ...` |
| Codex | `codex plugin ...` or `npx skills add ...` | `$let-him-cook ...` |
| Cursor | `npx skills add EnzoVezzaro/xqc-stack -g -a cursor` | `/let-him-cook ...` |
| OpenCode | `npx skills add EnzoVezzaro/xqc-stack -g -a opencode` | `Use the let-him-cook skill ...` |
| Gemini CLI | `gemini extensions install ...` | `Use the let-him-cook skill ...` |
| Any Agent Skills harness | `npx skills add EnzoVezzaro/xqc-stack -g` | ask for the skill by name |

## How it works

Each skill is a folder: `skills/<name>/SKILL.md` + `agents/openai.yaml` metadata. The markdown tells the agent when to use it, what to do, what to verify, and when to admit it can't. No magic binary. No hidden prompt injection. Just files your agent can read.

## Safety / honesty rules baked in

- No fake "I played the game" if there was no browser/runtime tool.
- No fake "10x faster" without before/after numbers.
- No swarm cosplay when there is only one task.
- No destructive git moves without permission.
- Timestamps are labeled by verification level (`chapter-verified`, `secondary-source`, etc.).

## Research / provenance

See [`research/`](research/):
- [`sources.json`](research/sources.json) — machine-readable source records
- [`timeline.json`](research/timeline.json) — Berman-sequence order
- [`coverage.md`](research/coverage.md) — what was verified vs not

## Dev

```bash
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
python3 -m http.server 8080 --directory docs
```

## Credits

- [Matthew Berman](https://www.youtube.com/@matthew_berman) ([@mberman84](https://github.com/mberman84)) for the video that kicked this whole thing off.
- [xQc](https://www.twitch.tv/xqc) and xQc Gaming for the absolute chaos and inspiration.
- [Lauren Tan](https://x.com/sugarhigh) ([@poteto](https://github.com/poteto)) and [Thariq](https://x.com/trq212) ([@thariqs](https://github.com/thariqs)) for sharing genuinely useful AI prompting and game development techniques.
- Built for fun by [@EnzoVezzaro](https://github.com/EnzoVezzaro) and contributors.

## A message for xQc

Yo xQc, if you're reading this, I had way too much fun watching your streams and building this thing. 😂

If you ever want your own custom AI coding stack, hit me up at [@EnzoVezzaro](https://github.com/EnzoVezzaro). I'd be happy to send it your way. No strings attached. 

I'm just a developer, and fan, who had way too much fun and wants to see how far we can take this madness.

Let's cook 🔥

## License

MIT © 2026 Enzo Vezzaro and contributors. Not affiliated with or endorsed by xQc or any platform named above.

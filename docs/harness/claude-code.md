# Claude Code installation and usage

## Install

Inside Claude Code:

```text
/plugin marketplace add EnzoVezzaro/xqc-stack
/plugin install xqc-stack@xqc-stack
```

Start a new session if the skills don't appear. Manage the install with `/plugin`.

## Use

Plugin skills are namespaced:

```text
/xqc-stack:let-him-cook build a small platformer and test the restart flow
/xqc-stack:rage-translator turn this voice note into acceptance criteria
/xqc-stack:play-your-game launch the project and report observed input bugs
```

## Limitations

A skill supplies instructions; it does not grant additional shell, browser, video, or subagent permissions. When a skill requires unavailable tools, it must report that instead of hallucinating execution.

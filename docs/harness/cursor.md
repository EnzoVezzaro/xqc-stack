# Cursor installation and usage

## Install

```bash
npx skills add EnzoVezzaro/xqc-stack -g -a cursor
```

The CLI keeps the shared copy in `~/.agents/skills` and links it for Cursor. Drop `-g` to install into the current project instead. The repo also has a Cursor plugin manifest, but this command works without waiting for a marketplace listing.

## Trigger a skill

Open Cursor Agent, type `/` and select `let-him-cook` from the skill menu if your version offers it:

```text
/let-him-cook implement this level selector and verify navigation
```

You can instead say: `Use the let-him-cook skill to implement this level selector and verify navigation.` Cursor may auto-select skills based on descriptions. In Settings, inspect **Rules / Skills** if slash-menu discovery differs by build.

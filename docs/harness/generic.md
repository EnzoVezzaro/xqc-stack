# Other Agent Skills-compatible harnesses

The standard unit is `skills/<id>/SKILL.md` with `name` and `description` YAML frontmatter, optional references and scripts.

## Install

```bash
npx skills add EnzoVezzaro/xqc-stack -g
```

This writes to `~/.agents/skills`, the shared convention. Drop `-g` to install into the current project's `.agents/skills` instead. Your harness must actually support reading that location; otherwise, point the CLI at it with `-a <agent>` or copy the skill folders to its documented discovery directory.

## Triggering

Say `Use the let-him-cook skill to <objective>` or invoke the skill by the syntax your harness documents. This repo never assumes that every agent provides slash commands, background workers, browser control or automatic deployment.

## Verification

Run `npx skills list -g` to see the installed skills. This verifies local files, not the model's actual capability to run the workflow.

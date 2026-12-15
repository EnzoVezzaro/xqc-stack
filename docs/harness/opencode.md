# OpenCode installation and usage

## Install

```bash
npx skills add EnzoVezzaro/xqc-stack -g -a opencode
```

The CLI keeps the shared copy in `~/.agents/skills`, which OpenCode reads as a compatibility path. Drop `-g` to install into the current project's `.agents/skills` instead.

## Use

In your OpenCode conversation, name the skill explicitly:

```text
Use the let-him-cook skill to implement a pause menu and verify keyboard navigation
Use the rage-translator skill to convert this messy task into a concrete spec
Use the swarm-it skill to split frontend and backend only if real workers are available
```

You can also ask naturally; OpenCode advertises permitted skills and the model loads them with its `skill` tool when relevant.

## Troubleshooting

Make sure the selected agent has skill permissions, the skill is enabled for automatic invocation, and the directory name matches the ID. An existing skill in a higher-precedence source can shadow the installed copy. Refer to [OpenCode skills docs](https://opencode.ai/docs/skills/) for source precedence and permissions. Restart or reload the session if newly installed skills are not visible.

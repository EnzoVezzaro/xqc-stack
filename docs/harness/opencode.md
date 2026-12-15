# OpenCode installation and usage

OpenCode uses the native \`skill\` tool. For skills, it discovers both \`.opencode/skills\` and compatibility directories such as \`.agents/skills\`.

## Install globally

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness opencode --scope user
python3 scripts/install.py --harness opencode --scope user --verify
\`\`\`

Writes \`~/.config/opencode/skills/<name>/SKILL.md\`.

## Install only for a project

\`\`\`bash
python3 scripts/install.py --harness opencode --project /absolute/path/to/your/project
\`\`\`

Writes \`<project>/.opencode/skills/<name>/SKILL.md\`.

## Use

In your OpenCode conversation, mention a specific skill with \`@\`:

\`\`\`text
Use the let-him-cook skill to implement a pause menu and verify keyboard navigation
Use the rage-translator skill to convert this messy task into a concrete spec
Use the swarm-it skill to split frontend and backend only if real workers are available
\`\`\`

You can also ask naturally; OpenCode advertises permitted skills and the model loads them with its \`skill\` tool when relevant.

## Troubleshooting

Make sure the selected agent has skill permissions, the skill is enabled for automatic invocation, and the directory name matches the ID. An existing skill in a higher-precedence source can shadow the installed copy. Refer to [OpenCode skills docs](https://opencode.ai/docs/skills/) for source precedence and permissions. Restart/reload the session if newly installed skills are not visible.

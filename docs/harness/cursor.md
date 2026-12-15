# Cursor installation and usage

xQc Stack uses the same native plugin layout as pstack: \`.cursor-plugin/plugin.json\` at the repository root, with \`skills/<name>/SKILL.md\` directories. It also provides a plain skill installation path.

## Manual install (works without a plugin marketplace)

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness cursor --scope user
python3 scripts/install.py --harness cursor --scope user --verify
\`\`\`

Skills go into \`~/.cursor/skills/<name>/SKILL.md\`. To install only for a project:

\`\`\`bash
python3 scripts/install.py --harness cursor --project /absolute/path/to/your/project
\`\`\`

That writes \`.cursor/skills/<name>/SKILL.md\` inside the project.

## Trigger a skill

Open Cursor Agent, type \`/\` and select \`let-him-cook\` from the skill menu if your version offers it:

\`\`\`text
/let-him-cook implement this level selector and verify navigation
\`\`\`

You can instead say: \`Use the let-him-cook skill to implement this level selector and verify navigation.\` Cursor may auto-select skills based on descriptions. In Settings, inspect **Rules / Skills** if slash-menu discovery differs by build.

## Native plugin packaging

The repository itself has \`.cursor-plugin/plugin.json\` and can be distributed as a Cursor plugin. Installation from Cursor's plugin catalog requires the plugin to be available through a configured marketplace; **do not assume** that typing \`/add-plugin xqc-stack\` works before it is listed there. Manual skill installation above works independently of that listing.

# Claude Code installation and usage

> Supports two independent approaches. Choose **one** to avoid duplicate skill IDs.

## Option A: native plugin (recommended for Claude Code)

Inside an interactive Claude Code session:

\`\`\`text
/plugin marketplace add EnzoVezzaro/xqc-stack
/plugin install xqc-stack@xqc-stack
\`\`\`

Start a new session if Claude Code does not immediately list the plugin skills. Claude plugin commands are namespaced:

\`\`\`text
/xqc-stack:let-him-cook build a small platformer and test the restart flow
/xqc-stack:rage-translator turn this voice note into acceptance criteria
/xqc-stack:play-your-game launch the project and report observed input bugs
\`\`\`

Use \`/plugin\` to manage or update the installation. If the marketplace add fails, use the manual method below. Plugin install is supported by the repository's \`.claude-plugin/marketplace.json\` and \`.claude-plugin/plugin.json\` manifests.

## Option B: manual skill directory

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness claude --scope user
python3 scripts/install.py --harness claude --scope user --verify
\`\`\`

Personal scope installs under \`~/.claude/skills/<name>/SKILL.md\`. For a specific project:

\`\`\`bash
python3 scripts/install.py --harness claude --project /absolute/path/to/your/project
\`\`\`

Project scope installs to \`/absolute/path/to/your/project/.claude/skills/\`.

With manual skills (not the plugin), use \`/let-him-cook ...\`, \`/mega-cook ...\` etc. Claude Code can also activate skills automatically based on task intent. **Do not use the plugin-prefixed command for a manual install.**

## Troubleshooting

Run \`python3 scripts/install.py --harness claude --scope user --verify\` and check the presence of \`~/.claude/skills/let-him-cook/SKILL.md\`. Restart Claude Code or open the skill picker. For plugin installs, inspect \`/plugin\`, then use the \`/xqc-stack:\` prefix.

## Limitations

A skill supplies instructions; it does not grant additional shell, browser, video, or subagent permissions. When a skill requires unavailable tools, it must report that instead of hallucinating execution.

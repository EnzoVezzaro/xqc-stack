# Codex installation and usage

Codex recognizes \`SKILL.md\` folders at \`~/.agents/skills\` for user scope and \`.agents/skills\` for repository scope.

## Install for every repository

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness codex --scope user
python3 scripts/install.py --harness codex --scope user --verify
\`\`\`

## Install for just one project

\`\`\`bash
python3 scripts/install.py --harness codex --project /absolute/path/to/your/project
python3 scripts/install.py --harness codex --project /absolute/path/to/your/project --verify
\`\`\`

Start Codex in your target project. Type \`$\` in the composer and select \`let-him-cook\`, or write:

\`\`\`text
$let-him-cook build an accessible settings panel with tests
$10x-it profile the slow API endpoint and measure before/after
$go-agane debug why the build started failing after the upgrade
\`\`\`

Some Codex experiences also expose \`/skills\` to browse installed skills. Natural-language requests can automatically activate matching skills; explicit \`$skill-name\` references are more reliable when you want one particular skill.

## Troubleshooting

If missing, verify \`~/.agents/skills/let-him-cook/SKILL.md\` or \`<project>/.agents/skills/let-him-cook/SKILL.md\`. Restart the Codex session. Avoid installing the same skill in multiple scopes unless you intentionally want a higher-priority override. Skill content does not grant GitHub, browser or filesystem permissions.

# Gemini CLI installation and usage

Gemini CLI supports native Agent Skills and a \`.agents/skills\` compatibility path.

## Install

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness gemini --scope user
python3 scripts/install.py --harness gemini --scope user --verify
\`\`\`

Global installation is \`~/.gemini/skills/<name>/SKILL.md\`; project installation:

\`\`\`bash
python3 scripts/install.py --harness gemini --project /absolute/path/to/your/project
\`\`\`

## Use

Run \`gemini\` in your intended project. In the interactive CLI:

\`\`\`text
/skills list
/skills reload
\`\`\`

Then ask:

\`\`\`text
Use the let-him-cook skill to build a playable game loop and test it.
Use the 10x-it skill to profile rendering and report actual numbers.
\`\`\`

Gemini can offer an activation confirmation; approve when you trust the skill. Skills are not necessarily separate slash commands: use \`/skills list\` to inspect discovery and natural-language activation for execution. Project skills may require trusted-workspace status.

See the [official Gemini CLI Agent Skills guide](https://geminicli.com/docs/cli/skills/).

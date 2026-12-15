# Other Agent Skills-compatible harnesses

The standard unit is \`skills/<id>/SKILL.md\` with \`name\` and \`description\` YAML frontmatter, optional references and scripts.

## Portable installation

Clone the repo and install to the shared convention:

\`\`\`bash
git clone https://github.com/EnzoVezzaro/xqc-stack.git
cd xqc-stack
python3 scripts/install.py --harness agents --scope user
python3 scripts/install.py --harness agents --scope user --verify
\`\`\`

Or for one project:

\`\`\`bash
python3 scripts/install.py --harness agents --project /absolute/path/to/your/project
\`\`\`

This writes \`~/.agents/skills\` or \`<project>/.agents/skills\`. Your harness must actually support reading that location; otherwise, copy the skill folders to its documented discovery directory.

## Triggering

Say \`Use the let-him-cook skill to <objective>\` or invoke the skill by the syntax your harness documents. This repo never assumes that every agent provides slash commands, background workers, browser control or automatic deployment.

## Verification

Run \`python3 scripts/validate.py\` at the checkout root and \`python3 scripts/install.py --harness agents --scope user --verify\` for the install. These verify local files, not the model's actual capability to run the workflow.

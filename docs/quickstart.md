# First cook: a five-minute walkthrough

1. **Choose one harness**: see [Claude Code](harness/claude-code.md), [Codex](harness/codex.md), [Cursor](harness/cursor.md), [OpenCode](harness/opencode.md), [Gemini CLI](harness/gemini-cli.md), or [generic](harness/generic.md).
2. **Install and verify**: run the documented \`python3 scripts/install.py --harness <name> --scope user\` and then \`--verify\`.
3. **Open your actual project** in the harness, not the xQc Stack source repo.
4. **Invoke the primary skill**: "Use let-him-cook to add a restart button to my game, run tests, and tell me what you could verify."
5. **Inspect evidence**: expect paths changed, commands run, observed behavior, untested areas, and next action. If your harness lacks playtesting or subagents, those limitations should be explicit.

## Common commands

\`\`\`bash
# All recognized harnesses, personal scope:
python3 scripts/install.py --harness all --scope user

# Preview without writing:
python3 scripts/install.py --harness cursor --scope user --dry-run

# Only the main skill:
python3 scripts/install.py --harness codex --scope user --skill let-him-cook

# Several selected skills:
python3 scripts/install.py --harness claude --scope user --skill mega-cook --skill go-agane

# A separate project's local skill directory:
python3 scripts/install.py --harness opencode --project /absolute/path/to/project

# Verify contents match this checkout:
python3 scripts/install.py --harness opencode --scope user --verify

# Overwrite only matching named skill destinations:
python3 scripts/install.py --harness claude --scope user --force

# List available skills:
python3 scripts/install.py --list

# Validate source skills and test installer:
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
\`\`\`

This installer performs no network requests and uses only Python's standard library. Review instructions before installing third-party skills, and never run a remote pipe-to-shell installer you have not inspected.

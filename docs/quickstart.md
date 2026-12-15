# First cook: a five-minute walkthrough

1. **Install for your harness**: run the one-line command in [Install](../README.md#install). No clone needed.
2. **Open your actual project** in the harness, not the xQc Stack source repo.
3. **Invoke the primary skill**: "Use let-him-cook to add a restart button to my game, run tests, and tell me what you could verify."
4. **Inspect evidence**: expect paths changed, commands run, observed behavior, untested areas, and next action. If your harness lacks playtesting or subagents, those limitations should be explicit.

## Useful commands

```bash
# List what is installed for your account
npx skills list -g

# Update installed skills
npx skills update -g

# Remove one skill
npx skills remove -g let-him-cook

# Contributors: validate the source and test the installer
python3 scripts/validate.py
python3 -m unittest discover -s tests -v
```

Review instructions before installing third-party skills. Skills run with the permissions of the agent that loads them.

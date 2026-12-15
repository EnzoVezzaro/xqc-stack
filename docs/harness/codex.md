# Codex installation and usage

## Install

```bash
codex plugin marketplace add EnzoVezzaro/xqc-stack
codex plugin add xqc-stack@xqc-stack
```

Restart Codex if the skills don't appear. Check the install with `codex plugin list`.

## Use

Start Codex in your target project. Type `$` in the composer and select `let-him-cook`, or write:

```text
$let-him-cook build an accessible settings panel with tests
$10x-it profile the slow API endpoint and measure before/after
$go-agane debug why the build started failing after the upgrade
```

Some Codex experiences also expose `/skills` to browse installed skills. Natural-language requests can automatically activate matching skills; explicit `$skill-name` references are more reliable when you want one particular skill.

## Troubleshooting

If a skill is missing, check `codex plugin list`, then restart the session. Skill content does not grant GitHub, browser or filesystem permissions.

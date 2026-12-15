# Gemini CLI installation and usage

## Install

```bash
gemini extensions install https://github.com/EnzoVezzaro/xqc-stack
```

The extension bundles every skill in this repo. Update it with `gemini extensions update --all`.

## Use

Run `gemini` in your intended project. In the interactive CLI:

```text
/skills list
/skills reload
```

Then ask:

```text
Use the let-him-cook skill to build a playable game loop and test it.
Use the 10x-it skill to profile rendering and report actual numbers.
```

Gemini can offer an activation confirmation; approve when you trust the skill. Skills are not necessarily separate slash commands: use `/skills list` to inspect discovery and natural-language activation for execution. Project skills may require trusted-workspace status.

See the [official Gemini CLI Agent Skills guide](https://geminicli.com/docs/cli/skills/).

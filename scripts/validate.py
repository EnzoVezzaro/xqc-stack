#!/usr/bin/env python3
"""Dependency-free skill structure checks."""
from pathlib import Path
import re
import sys
root = Path(__file__).resolve().parents[1] / "skills"
errors = []
names = set()
for folder in sorted(root.iterdir()):
    if not folder.is_dir():
        continue
    name = folder.name
    entry = folder / "SKILL.md"
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
        errors.append(f"{name}: invalid directory name")
    if not entry.exists():
        errors.append(f"{name}: missing SKILL.md")
        continue
    s = entry.read_text()
    if not s.startswith("---\n") or "\n---\n" not in s[4:]:
        errors.append(f"{name}: missing YAML frontmatter")
    for key in (f"name: {name}", "description: "):
        if key not in s.split("---", 2)[1]:
            errors.append(f"{name}: missing {key}")
    if not (folder / "agents/openai.yaml").exists():
        errors.append(f"{name}: missing metadata")
    names.add(name)
if len(names) < 15:
    errors.append(f"expected 15 skills; got {len(names)}")
if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Validated {len(names)} skills")

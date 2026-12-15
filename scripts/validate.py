#!/usr/bin/env python3
"""Dependency-free skill and research checks."""
from __future__ import annotations
from pathlib import Path
import json, re, sys

root = Path(__file__).resolve().parents[1]
skills_root = root / "skills"
errors = []
names = set()

for folder in sorted(skills_root.iterdir()):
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
    fm = s.split("---", 2)[1] if s.count("---") >= 2 else ""
    if f"name: {name}" not in fm and f'name: "{name}"' not in fm:
        errors.append(f"{name}: missing matching frontmatter name")
    if "description:" not in fm:
        errors.append(f"{name}: missing description")
    # metadata recommended but don't hard-fail old repos
    meta = folder / "agents/openai.yaml"
    if not meta.exists():
        errors.append(f"{name}: missing agents/openai.yaml metadata")
    names.add(name)

if len(names) < 15:
    errors.append(f"expected at least 15 skills; got {len(names)}")

# research checks
for rel in ["research/sources.json", "research/timeline.json", "research/coverage.md", "research/README.md"]:
    p = root / rel
    if not p.exists():
        errors.append(f"missing {rel}")
    elif p.suffix == ".json":
        try:
            json.loads(p.read_text())
        except Exception as e:
            errors.append(f"{rel}: invalid JSON: {e}")

# every skill should have at least one source record (warn-level represented as error? keep soft by note)
try:
    sources = json.loads((root/"research/sources.json").read_text())
    seen = {r.get("skill") for r in sources}
    missing = sorted(names - seen)
    for m in missing:
        errors.append(f"{m}: missing research source record")
except Exception:
    pass

# README link sanity
readme = (root/"README.md").read_text()
for sid in sorted(names):
    if f"skills/{sid}/SKILL.md" not in readme and f"(skills/{sid}/" not in readme:
        # only require link presence for core skills? require all to keep drift visible
        errors.append(f"README missing link/reference for skill {sid}")

if errors:
    print("\n".join(errors), file=sys.stderr)
    sys.exit(1)
print(f"Validated {len(names)} skills and research index")

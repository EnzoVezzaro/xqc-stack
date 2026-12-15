#!/usr/bin/env python3
"""Portable, conservative skill installer: no external dependencies."""
from pathlib import Path
import argparse
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
TARGETS = {
    "claude": Path.home() / ".claude" / "skills",
    "codex": Path.home() / ".agents" / "skills",
    "agents": Path.home() / ".agents" / "skills",
    "opencode": Path.home() / ".config" / "opencode" / "skills",
}

def main():
    parser = argparse.ArgumentParser(description="Install xQc Stack skills")
    parser.add_argument("--harness", choices=[*TARGETS, "all"], default="all")
    parser.add_argument("--skill", default="all", help="Skill directory name, or all")
    parser.add_argument("--project", type=Path, help="Install into this project instead of user home")
    parser.add_argument("--force", action="store_true", help="Replace preexisting skill folders")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    available = sorted(p for p in SKILLS.iterdir() if p.is_dir() and (p / "SKILL.md").exists())
    chosen = available if args.skill == "all" else [SKILLS / args.skill]
    if any(s not in available for s in chosen):
        parser.error("Unknown skill. See skills/ for names.")
    harnesses = ["claude", "codex", "opencode"] if args.harness == "all" else [args.harness]
    for harness in harnesses:
        dest = (args.project / (".claude/skills" if harness == "claude" else ".agents/skills" if harness in ("codex", "agents") else ".opencode/skills")) if args.project else TARGETS[harness]
        for source in chosen:
            target = dest / source.name
            if target.exists() and not args.force:
                print(f"SKIP: {target} already exists (use --force)", file=sys.stderr)
                continue
            print(f"{'PLAN' if args.dry_run else 'INSTALL'}: {source.name} -> {target}")
            if args.dry_run:
                continue
            dest.mkdir(parents=True, exist_ok=True)
            if target.exists():
                shutil.rmtree(target)
            shutil.copytree(source, target)
if __name__ == "__main__":
    main()

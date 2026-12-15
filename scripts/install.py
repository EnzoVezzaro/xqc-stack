#!/usr/bin/env python3
"""Install xQc Stack Agent Skills locally. Standard library only; no network access."""
from __future__ import annotations

import argparse
import filecmp
from pathlib import Path
import shutil
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"

# Verified native/compatibility paths for current harness releases.
DESTINATIONS = {
    "claude": (Path(".claude/skills"), Path(".claude/skills")),
    "codex": (Path(".agents/skills"), Path(".agents/skills")),
    "cursor": (Path(".cursor/skills"), Path(".cursor/skills")),
    "opencode": (Path(".config/opencode/skills"), Path(".opencode/skills")),
    "gemini": (Path(".gemini/skills"), Path(".gemini/skills")),
    "agents": (Path(".agents/skills"), Path(".agents/skills")),
}
ALL = ("claude", "codex", "cursor", "opencode", "gemini")
EXIT_MISMATCH = 2


def available_skills() -> dict[str, Path]:
    return {
        folder.name: folder
        for folder in sorted(SKILLS.iterdir())
        if folder.is_dir() and (folder / "SKILL.md").is_file()
    }


def same_tree(source: Path, target: Path) -> bool:
    if target.is_symlink() or not target.is_dir():
        return False
    src_files = {p.relative_to(source) for p in source.rglob("*") if p.is_file()}
    dst_files = {p.relative_to(target) for p in target.rglob("*") if p.is_file()}
    if src_files != dst_files:
        return False
    return all(
        not (target / rel).is_symlink()
        and filecmp.cmp(source / rel, target / rel, shallow=False)
        for rel in src_files
    )


def install(source: Path, target: Path, force: bool) -> str:
    if target.is_symlink():
        raise RuntimeError(f"Refusing to replace symlink: {target}")
    if target.exists() and not force:
        return "ALREADY CURRENT" if same_tree(source, target) else "SKIPPED (exists; use --force)"
    if target.exists() and not target.is_dir():
        raise RuntimeError(f"Refusing to replace non-directory: {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix=".xqc-stage-", dir=target.parent) as temp:
        staging = Path(temp) / source.name
        shutil.copytree(source, staging)
        if target.exists():
            shutil.rmtree(target)
        staging.rename(target)
    return "INSTALLED"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Install, inspect and verify xQc Stack skills")
    parser.add_argument("--harness", choices=[*DESTINATIONS, "all"], default="all")
    parser.add_argument("--scope", choices=["user", "project"], default="user")
    parser.add_argument("--project", type=Path, help="Target project root (implies project scope)")
    parser.add_argument("--skill", action="append", default=[], help="Skill name; repeatable, defaults to all")
    parser.add_argument("--list", action="store_true", help="Print available skill IDs and exit")
    parser.add_argument("--dry-run", action="store_true", help="Show target paths; make no changes")
    parser.add_argument("--verify", action="store_true", help="Compare installed skill contents with checkout")
    parser.add_argument("--force", action="store_true", help="Replace pre-existing skill directories")
    args = parser.parse_args(argv)

    choices = available_skills()
    if args.list:
        print("\n".join(choices))
        return 0
    selected = args.skill or list(choices)
    missing = sorted(set(selected) - choices.keys())
    if missing:
        parser.error(f"Unknown skills: {', '.join(missing)}. Run --list for options.")
    if args.verify and (args.dry_run or args.force):
        parser.error("--verify cannot be combined with --dry-run or --force")
    harnesses = ALL if args.harness == "all" else (args.harness,)
    project_scope = args.project is not None or args.scope == "project"
    base = (args.project or Path.cwd()).expanduser().resolve() if project_scope else Path.home()
    failed = False
    seen: set[Path] = set()

    for harness in harnesses:
        destination = base / DESTINATIONS[harness][1 if project_scope else 0]
        for name in dict.fromkeys(selected):
            target = destination / name
            if target in seen:
                continue
            seen.add(target)
            if args.verify:
                ok = same_tree(choices[name], target)
                print(f"{'OK' if ok else 'MISSING/DIFFERENT'} {target}")
                failed |= not ok
            elif args.dry_run:
                print(f"PLAN {choices[name]} -> {target}")
            else:
                try:
                    print(f"{install(choices[name], target, args.force)} {target}")
                except OSError as exc:
                    print(f"ERROR {target}: {exc}", file=sys.stderr)
                    failed = True
                except RuntimeError as exc:
                    print(f"ERROR {exc}", file=sys.stderr)
                    failed = True
    return EXIT_MISMATCH if failed else 0


if __name__ == "__main__":
    sys.exit(main())

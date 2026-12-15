"""Installer regression tests; temp projects only, no home modifications."""
import importlib.util
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
INSTALLER = ROOT / "scripts" / "install.py"


def run(*args):
    return subprocess.run([sys.executable, str(INSTALLER), *map(str, args)], capture_output=True, text=True)


class InstallerTests(unittest.TestCase):
    def test_list_has_entry_point(self):
        r = run("--list")
        self.assertEqual(r.returncode, 0, r.stderr)
        self.assertIn("let-him-cook", r.stdout)

    def test_project_install_and_verify(self):
        with tempfile.TemporaryDirectory() as temp:
            r = run("--harness", "codex", "--project", temp, "--skill", "let-him-cook")
            self.assertEqual(r.returncode, 0, r.stderr)
            installed = Path(temp) / ".agents/skills/let-him-cook/SKILL.md"
            self.assertTrue(installed.is_file())
            verified = run("--harness", "codex", "--project", temp, "--skill", "let-him-cook", "--verify")
            self.assertEqual(verified.returncode, 0, verified.stdout)

    def test_dry_run_makes_no_files(self):
        with tempfile.TemporaryDirectory() as temp:
            r = run("--harness", "cursor", "--project", temp, "--dry-run")
            self.assertEqual(r.returncode, 0, r.stderr)
            self.assertFalse((Path(temp) / ".cursor").exists())

    def test_existing_files_are_preserved_without_force(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / ".claude/skills/mega-cook"
            target.mkdir(parents=True)
            entry = target / "SKILL.md"
            entry.write_text("user content\n")
            self.assertEqual(run("--harness", "claude", "--project", temp, "--skill", "mega-cook").returncode, 0)
            self.assertEqual(entry.read_text(), "user content\n")
            self.assertEqual(run("--harness", "claude", "--project", temp, "--skill", "mega-cook", "--force").returncode, 0)
            self.assertTrue(entry.read_text().startswith("---"))

    def test_corrupted_install_fails_verify(self):
        with tempfile.TemporaryDirectory() as temp:
            p = Path(temp) / ".opencode/skills/let-him-cook"
            p.mkdir(parents=True)
            (p / "SKILL.md").write_text("broken")
            r = run("--harness", "opencode", "--project", temp, "--skill", "let-him-cook", "--verify")
            self.assertEqual(r.returncode, 2)

    def test_unknown_skill_fails(self):
        r = run("--skill", "nonexistent", "--dry-run")
        self.assertNotEqual(r.returncode, 0)

    def test_symlink_refusal(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            external = root / "outside"
            external.mkdir()
            dest = root / ".claude/skills"
            dest.mkdir(parents=True)
            (dest / "mega-cook").symlink_to(external, target_is_directory=True)
            r = run("--harness", "claude", "--project", root, "--skill", "mega-cook", "--force")
            self.assertEqual(r.returncode, 2)
            self.assertTrue((dest / "mega-cook").is_symlink())


if __name__ == "__main__":
    unittest.main()

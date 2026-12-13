"""Command-line contract tests for the skill repository checker."""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CHECKER = ROOT / "scripts" / "check_skill_words.py"


def make_skill(root: Path, *, body_words: int = 0, frontmatter: str | None = None,
               with_suite: bool = True) -> Path:
    skill_dir = root / ".agents" / "skills" / "demo"
    skill_dir.mkdir(parents=True)
    header = frontmatter or "---\nname: demo\ndescription: Demo skill.\n---\n"
    content = header + " ".join(f"word{i}" for i in range(body_words)) + "\n"
    skill = skill_dir / "SKILL.md"
    skill.write_text(content, encoding="utf-8")
    if with_suite:
        case_dir = root / "tests" / "cases" / "demo" / "basic"
        case_dir.mkdir(parents=True)
        (case_dir / "prompt.md").write_text("Do the demo task.\n", encoding="utf-8")
        (case_dir / "expected.json").write_text('{"criteria": []}\n', encoding="utf-8")
    return skill


class SkillWordCheckerTests(unittest.TestCase):
    def run_checker(self, root: Path) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(CHECKER), "--root", str(root)],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_accepts_exactly_100_wc_words(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = make_skill(root)
            current_words = len(skill.read_text(encoding="utf-8").split())
            with skill.open("a", encoding="utf-8") as stream:
                stream.write(" ".join(f"padding{i}" for i in range(100 - current_words)))

            result = self.run_checker(root)

            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rejects_101_wc_words(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            skill = make_skill(root)
            current_words = len(skill.read_text(encoding="utf-8").split())
            with skill.open("a", encoding="utf-8") as stream:
                stream.write(" ".join(f"padding{i}" for i in range(101 - current_words)))

            result = self.run_checker(root)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("100", result.stdout + result.stderr)

    def test_rejects_malformed_frontmatter(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_skill(root, frontmatter="name: demo\ndescription: Missing delimiters.\n")

            result = self.run_checker(root)

            self.assertNotEqual(result.returncode, 0)

    def test_rejects_skill_without_case_suite(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            make_skill(root, with_suite=False)

            result = self.run_checker(root)

            self.assertNotEqual(result.returncode, 0)
            self.assertIn("demo", result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()

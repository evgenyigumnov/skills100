"""Contracts for fixed case checks.

Case check schema: ``pre_run`` and ``post_run`` are arrays of objects with a
unique ``id`` and an ``argv`` string list. Each command runs without a shell in
the copied case workspace. Evidence kind ``check_sequence`` selects checks in
the listed order and returns each check's id, return code, stdout, stderr, and
launch error for exact CPU comparison.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from scripts import test_skills


def make_case(root: Path, expected: dict[str, object]) -> tuple[Path, Path, Path]:
    skill_dir = root / ".agents" / "skills" / "demo"
    skill_dir.mkdir(parents=True)
    (skill_dir / "SKILL.md").write_text(
        "---\nname: demo\ndescription: Demo skill.\n---\n", encoding="utf-8"
    )

    case_dir = root / "tests" / "cases" / "demo" / "basic"
    case_dir.mkdir(parents=True)
    (case_dir / "prompt.md").write_text("Complete the demo task.\n", encoding="utf-8")
    (case_dir / "expected.json").write_text(
        json.dumps(expected), encoding="utf-8"
    )

    fixture_dir = root / "tests" / "fixtures" / "demo" / "basic"
    fixture_dir.mkdir(parents=True)
    (fixture_dir / "seed.txt").write_text("seed\n", encoding="utf-8")
    return skill_dir, case_dir, fixture_dir


class FixedCaseCheckTests(unittest.TestCase):
    def test_pre_and_post_checks_capture_exact_results_in_order(self) -> None:
        expected = {
            "pre_run": [{"id": "baseline", "argv": ["python3", "probe.py", "before"]}],
            "post_run": [{"id": "fixed", "argv": ["python3", "probe.py", "after"]}],
            "criteria": [
                {
                    "id": "red-green-sequence",
                    "judge": "cpu",
                    "evidence": {"kind": "check_sequence", "ids": ["baseline", "fixed"]},
                    "expected": [
                        {
                            "id": "baseline",
                            "returncode": 1,
                            "stdout": "RED\n",
                            "stderr": "baseline stderr\n",
                            "error": None,
                        },
                        {
                            "id": "fixed",
                            "returncode": 0,
                            "stdout": "GREEN\n",
                            "stderr": "",
                            "error": None,
                        },
                    ],
                },
                {
                    "id": "changed-files",
                    "judge": "cpu",
                    "evidence": {"kind": "changed_files"},
                    "expected": ["answer.txt"],
                },
            ],
        }

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            _, case_dir, _ = make_case(root, expected)
            calls: list[tuple[list[str], str]] = []

            def fake_run(command: list[str], cwd: Path, **kwargs: object) -> dict[str, object]:
                calls.append((command, str(cwd)))
                if command[:3] == ["python3", "probe.py", "before"]:
                    return {
                        "returncode": 1,
                        "stdout": "RED\n",
                        "stderr": "baseline stderr\n",
                        "error": None,
                    }
                if command[:3] == ["python3", "probe.py", "after"]:
                    return {
                        "returncode": 0,
                        "stdout": "GREEN\n",
                        "stderr": "",
                        "error": None,
                    }
                if command == ["freehand", "--json", "-p", "-"]:
                    (cwd / "answer.txt").write_text("fixed\n", encoding="utf-8")
                    return {
                        "returncode": 0,
                        "stdout": '{"type":"result","result":"finished"}\n',
                        "stderr": "",
                        "error": None,
                    }
                self.fail(f"unexpected command: {command!r}")

            with (
                patch.object(test_skills, "_skill_is_visible", return_value=(True, "demo visible")),
                patch.object(test_skills, "_run_command", side_effect=fake_run),
            ):
                report = test_skills._run_case(root, "demo", case_dir, root / "artifacts", 10)

            self.assertEqual(report["overall"], "PASS")
            self.assertEqual(
                report["cpu_verdicts"],
                {"red-green-sequence": True, "changed-files": True},
            )
            self.assertEqual([command for command, _ in calls], [
                ["python3", "probe.py", "before"],
                ["freehand", "--json", "-p", "-"],
                ["python3", "probe.py", "after"],
            ])
            self.assertEqual(len({cwd for _, cwd in calls}), 1)
            self.assertTrue(Path(calls[0][1]).is_relative_to(root))
            evidence_path = Path(report["artifact_dir"]) / "evidence.json"
            evidence = json.loads(evidence_path.read_text(encoding="utf-8"))
            self.assertEqual(evidence["red-green-sequence"], expected["criteria"][0]["expected"])
            self.assertEqual(evidence["changed-files"], ["answer.txt"])

    def test_check_commands_require_argument_arrays_instead_of_shell_strings(self) -> None:
        expected = {
            "pre_run": [{"id": "unsafe", "argv": "python3 probe.py"}],
            "criteria": [{"id": "done", "judge": "cpu", "expected": True}],
        }

        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            _, case_dir, _ = make_case(root, expected)
            with patch.object(test_skills, "_run_command") as run_command:
                report = test_skills._run_case(root, "demo", case_dir, root / "artifacts", 10)

        self.assertEqual(report["overall"], "FAIL")
        self.assertTrue(report["errors"])
        run_command.assert_not_called()


if __name__ == "__main__":
    unittest.main()

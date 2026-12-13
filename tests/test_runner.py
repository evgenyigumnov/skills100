"""Contracts for fixed case checks and private tmux isolation.

Case check schema: ``pre_run`` and ``post_run`` are arrays of objects with a
unique ``id`` and an ``argv`` string list. Each command runs without a shell in
the copied case workspace. Evidence kind ``check_sequence`` selects checks in
the listed order and returns each check's id, return code, stdout, stderr, and
launch error for exact CPU comparison.
"""

from __future__ import annotations

import json
import socket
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


class IsolatedTmuxTests(unittest.TestCase):
    def test_tmux_sessions_evidence_returns_captured_session_names(self) -> None:
        runtime = {
            "execution": {"stdout": "", "stderr": "", "exit_code": 0},
            "events": [],
            "files": {},
            "changed_files": [],
            "tmux": {"server_started": True, "sessions": ["skills100-harness"]},
            "checks": {},
        }
        criteria = [
            {
                "id": "remaining-sessions",
                "judge": "cpu",
                "evidence": {"kind": "tmux_sessions"},
                "expected": ["skills100-harness"],
            }
        ]

        evidence = test_skills.evidence_for_criteria(criteria, runtime, Path("."))

        self.assertEqual(evidence, {"remaining-sessions": ["skills100-harness"]})

    def test_server_uses_recorded_socket_and_session_capture_uses_same_socket(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            temp_dir = Path(temp)
            server_socket: socket.socket | None = None
            start_commands: list[list[str]] = []

            def start_server(command: list[str], cwd: Path, **kwargs: object) -> dict[str, object]:
                nonlocal server_socket
                start_commands.append(command)
                self.assertIn("-S", command)
                socket_arg = Path(command[command.index("-S") + 1])
                if "display-message" in command:
                    return {"returncode": 0, "stdout": "%0\n", "stderr": "", "error": None}
                server_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                server_socket.bind(str(socket_arg))
                return {"returncode": 0, "stdout": "", "stderr": "", "error": None}

            try:
                with patch.object(test_skills, "_run_command", side_effect=start_server):
                    socket_path, env, state = test_skills._prepare_tmux(temp_dir, "basic")

                self.assertIsNotNone(socket_path)
                self.assertEqual(Path(state["socket"]), socket_path)
                self.assertEqual(Path(start_commands[0][start_commands[0].index("-S") + 1]), socket_path)
                self.assertEqual(env["TMUX_PANE"], "%0")

                def list_sessions(command: list[str], cwd: Path, **kwargs: object) -> dict[str, object]:
                    self.assertEqual(Path(command[command.index("-S") + 1]), socket_path)
                    if "list-sessions" in command:
                        stdout = "skills100-harness\nworker-red\n"
                    else:
                        self.assertIn("capture-pane", command)
                        stdout = "captured main pane\n"
                    return {
                        "returncode": 0,
                        "stdout": stdout,
                        "stderr": "",
                        "error": None,
                    }

                with patch.object(test_skills, "_run_command", side_effect=list_sessions):
                    test_skills._capture_tmux(socket_path, state, temp_dir, env)
                self.assertEqual(state["sessions"], ["skills100-harness", "worker-red"])
                self.assertEqual(state["main_pane_output"], "captured main pane\n")
            finally:
                if server_socket is not None:
                    server_socket.close()

    def test_cleanup_kills_private_sockets_and_preserves_unrelated_sockets(self) -> None:
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            private_dir = root / "private"
            private_dir.mkdir()
            isolated_path = private_dir / "default"
            worker_path = private_dir / "tmux-1000-worker"
            unrelated_path = root / "user-server"
            open_sockets: list[socket.socket] = []
            for path in (isolated_path, worker_path, unrelated_path):
                unix_socket = socket.socket(socket.AF_UNIX, socket.SOCK_STREAM)
                unix_socket.bind(str(path))
                open_sockets.append(unix_socket)

            killed: list[Path] = []

            def kill_server(command: list[str], cwd: Path, **kwargs: object) -> dict[str, object]:
                socket_arg = Path(command[command.index("-S") + 1])
                killed.append(socket_arg)
                socket_arg.unlink(missing_ok=True)
                return {"returncode": 0, "stdout": "", "stderr": "", "error": None}

            try:
                with patch.object(test_skills, "_run_command", side_effect=kill_server):
                    result = test_skills._stop_tmux(isolated_path, root, {})

                self.assertTrue(result["stopped"])
                self.assertEqual(set(killed), {isolated_path, worker_path})
                self.assertTrue(unrelated_path.exists())
            finally:
                for unix_socket in open_sockets:
                    unix_socket.close()


if __name__ == "__main__":
    unittest.main()

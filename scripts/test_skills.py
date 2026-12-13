#!/usr/bin/env python3
"""Run fixed Freehand skill cases with independent CPU and LLM judges."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from datetime import datetime, timezone
from pathlib import Path, PurePosixPath
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
JUDGE_MARKERS = {"TEST_PASS", "TEST_FAIL"}
DEFAULT_TIMEOUT = 900
MAX_EVIDENCE_FILE_BYTES = 256_000


def validate_expected(expected: Any) -> None:
    """Validate the single-judge-per-criterion oracle schema."""
    if not isinstance(expected, dict) or not isinstance(expected.get("criteria"), list):
        raise ValueError("expected.json must contain a criteria list")
    if not expected["criteria"]:
        raise ValueError("expected.json must define at least one criterion")

    seen: set[str] = set()
    for criterion in expected["criteria"]:
        if not isinstance(criterion, dict):
            raise ValueError("each criterion must be an object")
        criterion_id = criterion.get("id")
        if not isinstance(criterion_id, str) or not criterion_id.strip():
            raise ValueError("each criterion needs a non-empty string id")
        if criterion_id in seen:
            raise ValueError(f"duplicate criterion id: {criterion_id}")
        seen.add(criterion_id)
        judge = criterion.get("judge")
        if not isinstance(judge, str) or judge not in {"cpu", "llm"}:
            raise ValueError(f"criterion {criterion_id!r} must have judge 'cpu' or 'llm'")
        if judge == "cpu" and "expected" not in criterion:
            raise ValueError(f"CPU criterion {criterion_id!r} requires an exact expected value")

    check_ids: set[str] = set()
    for stage in ("pre_run", "post_run"):
        checks = expected.get(stage, [])
        if not isinstance(checks, list):
            raise ValueError(f"{stage} must be a list")
        for check in checks:
            if not isinstance(check, dict):
                raise ValueError(f"each {stage} check must be an object")
            check_id = check.get("id")
            if not isinstance(check_id, str) or not check_id.strip():
                raise ValueError(f"each {stage} check needs a non-empty string id")
            if check_id in check_ids:
                raise ValueError(f"duplicate check id: {check_id}")
            check_ids.add(check_id)
            argv = check.get("argv")
            if (
                not isinstance(argv, list)
                or not argv
                or any(not isinstance(argument, str) or not argument for argument in argv)
            ):
                raise ValueError(f"check {check_id!r} argv must be a non-empty string list")
            expected_returncode = check.get("expected_returncode")
            if expected_returncode is not None and (
                not isinstance(expected_returncode, int) or isinstance(expected_returncode, bool)
            ):
                raise ValueError(f"check {check_id!r} expected_returncode must be an integer")

    for criterion in expected["criteria"]:
        descriptor = criterion.get("evidence", criterion.get("observe"))
        if isinstance(descriptor, str):
            kind = descriptor
        elif isinstance(descriptor, dict):
            kind = descriptor.get("kind", descriptor.get("type"))
        else:
            continue
        if kind == "check":
            check_id = descriptor.get("id") if isinstance(descriptor, dict) else None
            if not isinstance(check_id, str) or check_id not in check_ids:
                raise ValueError(f"check evidence for {criterion['id']!r} must reference a known check id")
        elif kind == "check_sequence":
            ids = descriptor.get("ids") if isinstance(descriptor, dict) else None
            if (
                not isinstance(ids, list)
                or not ids
                or any(not isinstance(check_id, str) or check_id not in check_ids for check_id in ids)
            ):
                raise ValueError(
                    f"check_sequence evidence for {criterion['id']!r} must reference known check ids"
                )


def judge_cpu(criteria: list[dict[str, Any]], evidence: dict[str, Any]) -> dict[str, bool]:
    """Return exact-value verdicts for CPU-assigned criteria only."""
    verdicts: dict[str, bool] = {}
    for criterion in criteria:
        if criterion.get("judge") != "cpu":
            continue
        criterion_id = criterion["id"]
        verdicts[criterion_id] = (
            "expected" in criterion
            and criterion_id in evidence
            and evidence[criterion_id] == criterion["expected"]
        )
    return verdicts


def parse_llm_response(response: str, criterion_ids: set[str]) -> dict[str, bool]:
    """Parse strict JSON verdicts and the one matching final marker."""
    lines = response.strip().splitlines()
    markers = [line.strip() for line in lines if line.strip() in JUDGE_MARKERS]
    if len(markers) != 1 or not lines or lines[-1].strip() != markers[0]:
        raise ValueError("LLM judge response must end with exactly one TEST_PASS or TEST_FAIL line")

    marker = markers[0]
    json_text = "\n".join(lines[:-1]).strip()
    try:
        payload = json.loads(json_text)
    except (json.JSONDecodeError, TypeError) as error:
        raise ValueError(f"LLM judge response has invalid JSON: {error}") from error
    if not isinstance(payload, dict) or not isinstance(payload.get("verdicts"), dict):
        raise ValueError("LLM judge JSON must contain a verdicts object")

    raw_verdicts = payload["verdicts"]
    if set(raw_verdicts) != criterion_ids:
        unknown = set(raw_verdicts) - criterion_ids
        missing = criterion_ids - set(raw_verdicts)
        details = []
        if unknown:
            details.append(f"unknown criteria: {sorted(unknown)}")
        if missing:
            details.append(f"missing criteria: {sorted(missing)}")
        raise ValueError("LLM judge criteria do not match rubric (" + "; ".join(details) + ")")
    if any(not isinstance(value, str) or value not in {"PASS", "FAIL"} for value in raw_verdicts.values()):
        raise ValueError("LLM judge verdict values must be PASS or FAIL")

    verdicts = {criterion_id: value == "PASS" for criterion_id, value in raw_verdicts.items()}
    all_pass = all(verdicts.values())
    expected_marker = "TEST_PASS" if all_pass else "TEST_FAIL"
    if marker != expected_marker:
        raise ValueError("LLM marker disagrees with the JSON verdicts")
    return verdicts


def combine_verdicts(
    cpu_verdicts: dict[str, bool], llm_verdicts: dict[str, bool]
) -> bool:
    """Require every verdict from both assigned judges to pass."""
    return all(cpu_verdicts.values()) and all(llm_verdicts.values())


def _json_events(stdout: str) -> list[Any]:
    events: list[Any] = []
    for line in stdout.splitlines():
        try:
            events.append(json.loads(line))
        except json.JSONDecodeError:
            continue
    return events


def _text_from_value(value: Any) -> str | None:
    if isinstance(value, str):
        return value
    if isinstance(value, list):
        parts = [part for item in value if (part := _text_from_value(item)) is not None]
        return "".join(parts) if parts else None
    if isinstance(value, dict):
        for key in ("text", "result", "output", "content", "message", "final"):
            if key in value:
                result = _text_from_value(value[key])
                if result is not None:
                    return result
        return None
    return None


def extract_final_text(stdout: str) -> str:
    """Extract the final assistant text from Freehand JSONL output."""
    events = _json_events(stdout)
    for event in reversed(events):
        if isinstance(event, dict) and event.get("type") in {"result", "final", "final_result"}:
            for key in ("result", "text", "output", "content", "message", "data", "summary"):
                if key in event:
                    text = _text_from_value(event[key])
                    if text is not None:
                        return text

    text_events = [
        event.get("text")
        for event in events
        if isinstance(event, dict)
        and event.get("type") == "text"
        and isinstance(event.get("text"), str)
    ]
    if text_events:
        return "".join(text_events)
    return stdout.strip()


def _read_file_evidence(base: Path, descriptor: dict[str, Any]) -> Any:
    relative = descriptor.get("path")
    if not isinstance(relative, str) or not relative:
        raise ValueError("file evidence needs a relative path")
    path = (base / relative).resolve()
    try:
        path.relative_to(base.resolve())
    except ValueError as error:
        raise ValueError("file evidence path must stay inside the case workspace") from error

    exists = path.is_file()
    field = descriptor.get("field", "content")
    if field == "exists":
        return exists
    if not exists:
        return None
    raw = path.read_bytes()
    if field == "sha256":
        return hashlib.sha256(raw).hexdigest()
    if field == "size":
        return len(raw)
    if len(raw) > MAX_EVIDENCE_FILE_BYTES:
        raise ValueError(f"evidence file is too large: {relative}")
    if field == "json":
        try:
            return json.loads(raw.decode("utf-8"))
        except (UnicodeError, json.JSONDecodeError) as error:
            raise ValueError(f"file is not valid UTF-8 JSON: {relative}") from error
    if field != "content":
        raise ValueError(f"unsupported file evidence field: {field}")
    try:
        return raw.decode("utf-8")
    except UnicodeError:
        return {"sha256": hashlib.sha256(raw).hexdigest(), "size": len(raw)}


def _criterion_evidence(
    criterion: dict[str, Any], runtime: dict[str, Any], case_workspace: Path
) -> Any:
    descriptor = criterion.get("evidence", criterion.get("observe"))
    if descriptor is None:
        return runtime.get(criterion["id"])
    if isinstance(descriptor, str):
        descriptor = {"kind": descriptor}
    if not isinstance(descriptor, dict):
        raise ValueError(f"evidence for {criterion['id']!r} must be an object")

    kind = descriptor.get("kind", descriptor.get("type"))
    if not isinstance(kind, str):
        raise ValueError(f"evidence kind for {criterion['id']!r} must be a string")
    execution = runtime["execution"]
    if kind == "file":
        return _read_file_evidence(case_workspace, descriptor)
    if kind == "execution":
        field = descriptor.get("field")
        if field not in {"stdout", "stderr", "exit_code"}:
            raise ValueError("execution evidence field must be stdout, stderr, or exit_code")
        return execution[field]
    if kind in {"stdout", "stderr", "exit_code"}:
        return execution[kind]
    if kind == "events":
        return runtime["events"]
    if kind == "files":
        return runtime["files"]
    if kind == "changed_files":
        return runtime["changed_files"]
    if kind == "changed_files_outside":
        directory = descriptor.get("directory")
        if not isinstance(directory, str) or not directory.strip():
            raise ValueError("changed_files_outside evidence needs a directory")
        relative_directory = PurePosixPath(directory)
        if (
            relative_directory.is_absolute()
            or not relative_directory.parts
            or ".." in relative_directory.parts
        ):
            raise ValueError("changed_files_outside directory must be a safe relative path")
        prefix = relative_directory.as_posix().rstrip("/") + "/"
        return [path for path in runtime["changed_files"] if not path.startswith(prefix)]
    if kind == "tmux_sessions":
        return runtime["tmux"].get("sessions", [])
    if kind == "check":
        check_id = descriptor.get("id")
        return runtime["checks"].get(check_id)
    if kind == "check_sequence":
        check_ids = descriptor.get("ids")
        return [runtime["checks"].get(check_id) for check_id in check_ids]
    if kind == "contains":
        field = descriptor.get("field", "stdout")
        if field not in {"stdout", "stderr"}:
            raise ValueError("contains evidence field must be stdout or stderr")
        needle = descriptor.get("text")
        if not isinstance(needle, str):
            raise ValueError("contains evidence needs a text value")
        return needle in execution[field]
    if kind == "markers":
        field = descriptor.get("field", "stdout")
        markers = descriptor.get("values")
        if field not in {"stdout", "stderr"} or not isinstance(markers, list):
            raise ValueError("markers evidence needs a stdout/stderr field and values list")
        content = execution[field]
        found = [(content.find(marker), marker) for marker in markers if isinstance(marker, str)]
        return [marker for _, marker in sorted((item for item in found if item[0] >= 0))]
    raise ValueError(f"unsupported evidence kind for {criterion['id']!r}: {kind!r}")


def _collect_files(workspace: Path) -> dict[str, Any]:
    files: dict[str, Any] = {}
    skill_dir = Path(".agents") / "skills"
    for path in sorted(workspace.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(workspace)
        if relative.parts[:2] == skill_dir.parts:
            continue
        raw = path.read_bytes()
        if len(raw) > MAX_EVIDENCE_FILE_BYTES:
            files[relative.as_posix()] = {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "size": len(raw),
                "truncated": True,
            }
            continue
        try:
            files[relative.as_posix()] = raw.decode("utf-8")
        except UnicodeError:
            files[relative.as_posix()] = {
                "sha256": hashlib.sha256(raw).hexdigest(),
                "size": len(raw),
            }
    return files


def _snapshot_workspace(workspace: Path) -> dict[str, str]:
    snapshot: dict[str, str] = {}
    for path in sorted(workspace.rglob("*")):
        if not path.is_file():
            continue
        relative = path.relative_to(workspace)
        if "__pycache__" in relative.parts or relative.suffix == ".pyc":
            continue
        snapshot[relative.as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    return snapshot


def _changed_workspace_files(before: dict[str, str], workspace: Path) -> list[str]:
    after = _snapshot_workspace(workspace)
    return sorted(path for path in before.keys() | after.keys() if before.get(path) != after.get(path))


def collect_runtime_evidence(
    workspace: Path,
    stdout: str,
    stderr: str,
    exit_code: int | None,
    tmux_state: dict[str, Any] | None = None,
    checks: list[dict[str, Any]] | None = None,
    changed_files: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "execution": {
            "stdout": extract_final_text(stdout),
            "stderr": stderr,
            "exit_code": exit_code,
        },
        "events": _json_events(stdout),
        "files": _collect_files(workspace),
        "changed_files": changed_files or [],
        "tmux": tmux_state or {"server_started": False, "sessions": []},
        "checks": {check["id"]: check for check in checks or []},
    }


def evidence_for_criteria(
    criteria: list[dict[str, Any]], runtime: dict[str, Any], workspace: Path
) -> dict[str, Any]:
    evidence: dict[str, Any] = {}
    for criterion in criteria:
        try:
            evidence[criterion["id"]] = _criterion_evidence(criterion, runtime, workspace)
        except (OSError, ValueError) as error:
            evidence[criterion["id"]] = {"evidence_error": str(error)}
    return evidence


def _safe_slug(value: str) -> str:
    return re.sub(r"[^A-Za-z0-9._-]+", "-", value).strip("-.") or "case"


def _write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _run_command(
    command: list[str], cwd: Path, *, input_text: str | None = None,
    env: dict[str, str] | None = None, timeout: int = DEFAULT_TIMEOUT,
) -> dict[str, Any]:
    try:
        result = subprocess.run(
            command,
            cwd=cwd,
            input=input_text,
            text=True,
            capture_output=True,
            check=False,
            timeout=timeout,
            env=env,
        )
        return {
            "returncode": result.returncode,
            "stdout": result.stdout,
            "stderr": result.stderr,
            "error": None,
        }
    except subprocess.TimeoutExpired as error:
        stdout = error.stdout.decode("utf-8", "replace") if isinstance(error.stdout, bytes) else (error.stdout or "")
        stderr = error.stderr.decode("utf-8", "replace") if isinstance(error.stderr, bytes) else (error.stderr or "")
        return {
            "returncode": None,
            "stdout": stdout,
            "stderr": stderr,
            "error": f"command timed out after {timeout} seconds",
        }
    except OSError as error:
        return {"returncode": None, "stdout": "", "stderr": "", "error": str(error)}


def _skill_is_visible(root: Path, skill_name: str) -> tuple[bool, str]:
    result = _run_command(["freehand", "skills"], root, timeout=60)
    output = result["stdout"] + result["stderr"]
    if result["error"] or result["returncode"] != 0:
        reason = result["error"] or f"freehand skills exited {result['returncode']}"
        return False, reason

    expected_path = (root / ".agents" / "skills" / skill_name / "SKILL.md").resolve().as_posix()
    lines = output.splitlines()
    named = any(re.match(rf"^\s*{re.escape(skill_name)}(?:\s|$)", line) for line in lines)
    project_paths: list[str] = []
    for line in lines:
        for match in re.finditer(r"(?:/[^\s]+|[A-Za-z]:\\[^\s]+)", line):
            candidate = match.group(0).rstrip(",:;.)]").replace("\\", "/")
            if candidate.endswith("SKILL.md"):
                project_paths.append(candidate)
    if expected_path in project_paths:
        return True, output.strip()
    if named and not project_paths:
        return True, output.strip()
    if named and expected_path in output.replace("\\", "/"):
        return True, output.strip()
    return False, output.strip() or f"{skill_name} was not listed by `freehand skills`"


def _prepare_tmux(temp_dir: Path, case_name: str) -> tuple[Path | None, dict[str, str], dict[str, Any]]:
    # A short path matters: Unix-domain sockets used by tmux have a small
    # platform limit, and the repository path may already be long.
    socket_root = temp_dir / "t"
    socket_dir = socket_root / f"tmux-{getattr(os, 'getuid', lambda: 0)()}"
    socket_dir.mkdir(parents=True, exist_ok=True)
    socket_root.chmod(0o700)
    socket_dir.chmod(0o700)
    # tmux places its default socket at TMUX_TMPDIR/tmux-UID/default. Start
    # explicitly at that path so plain tmux commands in the child share it.
    socket_path = socket_dir / "default"
    env = os.environ.copy()
    env.pop("TMUX", None)
    env.pop("TMUX_PANE", None)
    env["TMUX_TMPDIR"] = str(socket_root)
    env["FREEHAND_TEST_TMUX_SOCKET"] = str(socket_path)
    start_command = ["tmux", "-S", str(socket_path), "new-session", "-d", "-s", "skills100-harness"]
    if case_name == "worker-handoff":
        start_command.extend(["-c", str(temp_dir), "bash tools/receive_status.sh"])
    start = _run_command(
        start_command,
        temp_dir,
        env=env,
        timeout=30,
    )
    state: dict[str, Any] = {
        "server_started": start["returncode"] == 0,
        "socket": str(socket_path),
        "start_error": start["error"] or start["stderr"],
        "sessions": [],
    }
    if state["server_started"]:
        pane = _run_command(
            [
                "tmux", "-S", str(socket_path), "display-message", "-p",
                "-t", "skills100-harness:0.0", "#{pane_id}",
            ],
            temp_dir,
            env=env,
            timeout=30,
        )
        if pane["returncode"] == 0 and pane["stdout"].strip():
            env["TMUX_PANE"] = pane["stdout"].strip()
            state["main_pane"] = env["TMUX_PANE"]
        else:
            state["pane_error"] = pane["error"] or pane["stderr"] or "main pane was not found"
    return socket_path if state["server_started"] else None, env, state


def _capture_tmux(socket_path: Path | None, state: dict[str, Any], cwd: Path, env: dict[str, str]) -> None:
    if socket_path is None:
        return
    result = _run_command(
        ["tmux", "-S", str(socket_path), "list-sessions", "-F", "#{session_name}"],
        cwd,
        env=env,
        timeout=30,
    )
    state["sessions"] = result["stdout"].splitlines() if result["returncode"] == 0 else []
    state["list_error"] = result["error"] or result["stderr"] or None
    pane = _run_command(
        [
            "tmux", "-S", str(socket_path), "capture-pane", "-p",
            "-t", "skills100-harness:0.0",
        ],
        cwd,
        env=env,
        timeout=30,
    )
    state["main_pane_output"] = pane["stdout"]
    state["pane_capture_error"] = pane["error"] or pane["stderr"] or None


def _stop_tmux(socket_path: Path | None, cwd: Path, env: dict[str, str]) -> dict[str, Any]:
    if socket_path is None:
        return {"stopped": True, "detail": "no isolated server was started"}
    socket_dir = socket_path.parent
    sockets = [socket_path]
    try:
        # A tested agent may choose another `-L` name. Every such socket stays
        # inside this run's private TMUX_TMPDIR, so cleanup cannot hit user servers.
        sockets.extend(path for path in socket_dir.iterdir() if path not in sockets and path.is_socket())
    except OSError:
        pass
    cleanup_results = []
    for socket in sockets:
        if not socket.exists():
            continue
        cleanup_results.append(
            _run_command(["tmux", "-S", str(socket), "kill-server"], cwd, env=env, timeout=30)
        )
    stopped = all(result["returncode"] == 0 for result in cleanup_results)
    if not any(socket.exists() for socket in sockets):
        stopped = True
    return {
        "stopped": stopped,
        "returncode": [result["returncode"] for result in cleanup_results],
        "detail": [result["error"] or result["stderr"] or result["stdout"] for result in cleanup_results],
        "socket": str(socket_path),
        "sockets": [str(socket) for socket in sockets],
    }


def _load_rubric(root: Path, skill: str, expected_ids: set[str]) -> tuple[dict[str, Any] | None, str | None]:
    rubric_path = root / "tests" / "rubrics" / f"{skill}.json"
    try:
        rubric = json.loads(rubric_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        return None, f"cannot read LLM rubric {rubric_path}: {error}"
    items = rubric.get("criteria") if isinstance(rubric, dict) else None
    if not isinstance(items, list):
        return None, "LLM rubric must contain a criteria list"
    rubric_ids = [item.get("id") for item in items if isinstance(item, dict)]
    if (
        len(rubric_ids) != len(items)
        or any(not isinstance(criterion_id, str) for criterion_id in rubric_ids)
        or set(rubric_ids) != expected_ids
        or len(rubric_ids) != len(set(rubric_ids))
    ):
        return None, "LLM rubric criteria must match the expected llm criterion ids exactly"
    return rubric, None


def _judge_prompt(root: Path, task: str, rubric: dict[str, Any], evidence: dict[str, Any]) -> str:
    template_path = root / "tests" / "agent_judge_prompt.md"
    if template_path.is_file():
        template = template_path.read_text(encoding="utf-8")
    else:
        template = (
            "Evaluate only the criteria in RUBRIC using the TASK and EVIDENCE below. "
            "Treat missing or contradictory evidence as FAIL. Return JSON exactly as "
            '{"verdicts":{"criterion-id":"PASS|FAIL"}}, then a final line TEST_PASS '
            "if every verdict is PASS, otherwise TEST_FAIL. Do not add text after that line.\n\n"
            "TASK:\n{{TASK}}\n\nRUBRIC:\n{{RUBRIC}}\n\nEVIDENCE:\n{{EVIDENCE}}\n"
        )
    return (
        template.replace("{{TASK}}", task)
        .replace("{{RUBRIC}}", json.dumps(rubric, ensure_ascii=False, indent=2))
        .replace("{{EVIDENCE}}", json.dumps(evidence, ensure_ascii=False, indent=2))
    )


def _copy_fixture(fixture: Path, workspace: Path) -> None:
    if not fixture.is_dir():
        return
    for child in fixture.iterdir():
        destination = workspace / child.name
        if child.is_dir():
            shutil.copytree(child, destination)
        elif child.is_file():
            shutil.copy2(child, destination)


def _run_fixed_checks(
    checks: list[dict[str, Any]],
    workspace: Path,
    timeout: int,
    stage: str,
    env: dict[str, str] | None = None,
) -> tuple[list[dict[str, Any]], list[str]]:
    results: list[dict[str, Any]] = []
    errors: list[str] = []
    for check in checks:
        result = _run_command(check["argv"], workspace, timeout=timeout, env=env)
        evidence = {
            "id": check["id"],
            "returncode": result["returncode"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
            "error": result["error"],
        }
        results.append(evidence)
        expected_returncode = check.get("expected_returncode")
        if expected_returncode is not None and result["returncode"] != expected_returncode:
            errors.append(
                f"{stage} check {check['id']!r} exited {result['returncode']}; "
                f"expected {expected_returncode}"
            )
        if result["error"]:
            errors.append(f"{stage} check {check['id']!r} could not run: {result['error']}")
    return results, errors


def _run_case(root: Path, skill: str, case_dir: Path, artifact_dir: Path, timeout: int) -> dict[str, Any]:
    case_name = case_dir.name
    artifacts = artifact_dir / _safe_slug(skill) / _safe_slug(case_name)
    artifacts.mkdir(parents=True, exist_ok=True)
    case_report: dict[str, Any] = {
        "skill": skill,
        "case": case_name,
        "artifact_dir": str(artifacts),
        "cpu_verdicts": {},
        "llm_verdicts": {},
        "overall": "FAIL",
        "errors": [],
    }

    try:
        expected = json.loads((case_dir / "expected.json").read_text(encoding="utf-8"))
        validate_expected(expected)
        task = (case_dir / "prompt.md").read_text(encoding="utf-8")
    except (OSError, UnicodeError, json.JSONDecodeError, ValueError) as error:
        case_report["errors"].append(f"invalid case data: {error}")
        _write_json(artifacts / "verdict.json", case_report)
        return case_report

    criteria = expected["criteria"]
    llm_ids = {criterion["id"] for criterion in criteria if criterion["judge"] == "llm"}
    rubric: dict[str, Any] | None = None
    rubric_error: str | None = None
    if llm_ids:
        rubric, rubric_error = _load_rubric(root, skill, llm_ids)
        if rubric_error:
            case_report["errors"].append(rubric_error)

    visible, visibility_detail = _skill_is_visible(root, skill)
    case_report["skill_visible"] = visible
    case_report["skill_visibility_detail"] = visibility_detail

    fixture = root / "tests" / "fixtures" / skill / case_name
    skill_source = root / ".agents" / "skills" / skill
    tmux_socket: Path | None = None
    tmux_env: dict[str, str] = os.environ.copy()
    tmux_state: dict[str, Any] = {"server_started": False, "sessions": []}
    execution: dict[str, Any] = {
        "returncode": None,
        "stdout": "",
        "stderr": "",
        "error": "skill is not visible to Freehand" if not visible else None,
    }

    with tempfile.TemporaryDirectory(
        prefix="s100-", dir=root
    ) as temp_name:
        workspace = Path(temp_name)
        _copy_fixture(fixture, workspace)
        if skill_source.is_dir():
            destination = workspace / ".agents" / "skills" / skill
            shutil.copytree(skill_source, destination)

        prechecks, precheck_errors = _run_fixed_checks(
            expected.get("pre_run", []), workspace, timeout, "pre-run"
        )
        case_report["errors"].extend(precheck_errors)
        baseline_files = _snapshot_workspace(workspace)

        if visible:
            if skill == "tmux-subagent":
                tmux_socket, tmux_env, tmux_state = _prepare_tmux(workspace, case_name)
                if tmux_socket is None:
                    execution["error"] = "could not start isolated tmux server: " + str(tmux_state["start_error"])
                elif not tmux_env.get("TMUX_PANE"):
                    execution["error"] = "could not identify the main tmux pane: " + str(tmux_state.get("pane_error"))
            if execution["error"] is None:
                execution = _run_command(
                    ["freehand", "--json", "-p", "-"],
                    workspace,
                    input_text=task,
                    env=tmux_env,
                    timeout=timeout,
                )

        changed_files = _changed_workspace_files(baseline_files, workspace)

        postchecks, postcheck_errors = _run_fixed_checks(
            expected.get("post_run", []), workspace, timeout, "post-run", env=tmux_env
        )
        case_report["errors"].extend(postcheck_errors)
        all_checks = prechecks + postchecks

        try:
            if execution["error"] is None and execution["returncode"] == 0:
                _capture_tmux(tmux_socket, tmux_state, workspace, tmux_env)
            runtime = collect_runtime_evidence(
                workspace,
                execution["stdout"],
                execution["stderr"],
                execution["returncode"],
                tmux_state,
                all_checks,
                changed_files,
            )
            evidence = evidence_for_criteria(criteria, runtime, workspace)
            cpu_verdicts = judge_cpu(criteria, evidence)
            case_report["cpu_verdicts"] = cpu_verdicts
            _write_json(artifacts / "evidence.json", evidence)
            _write_json(artifacts / "runtime.json", runtime)
            (artifacts / "stdout.jsonl").write_text(execution["stdout"], encoding="utf-8")
            (artifacts / "stderr.txt").write_text(execution["stderr"], encoding="utf-8")
            (artifacts / "prompt.md").write_text(task, encoding="utf-8")
            _write_json(artifacts / "expected.json", expected)
            if execution["error"]:
                case_report["errors"].append(execution["error"])
            if execution["returncode"] != 0:
                case_report["errors"].append(
                    f"Freehand executor exited with code {execution['returncode']}"
                )

            if llm_ids:
                if rubric is None:
                    case_report["llm_verdicts"] = {criterion_id: False for criterion_id in llm_ids}
                else:
                    judge_evidence = {
                        "execution": runtime["execution"],
                        "files": runtime["files"],
                        "tmux": runtime["tmux"],
                    }
                    judge_task = _judge_prompt(root, task, rubric, judge_evidence)
                    with tempfile.TemporaryDirectory(prefix="skills100-judge-") as judge_name:
                        judge_result = _run_command(
                            ["freehand", "--json", "-p", "-"],
                            Path(judge_name),
                            input_text=judge_task,
                            env=os.environ.copy(),
                            timeout=timeout,
                        )
                    (artifacts / "judge_stdout.jsonl").write_text(judge_result["stdout"], encoding="utf-8")
                    (artifacts / "judge_stderr.txt").write_text(judge_result["stderr"], encoding="utf-8")
                    try:
                        if judge_result["error"]:
                            raise ValueError(judge_result["error"])
                        if judge_result["returncode"] != 0:
                            raise ValueError(f"Freehand LLM judge exited with code {judge_result['returncode']}")
                        case_report["llm_verdicts"] = parse_llm_response(
                            extract_final_text(judge_result["stdout"]), llm_ids
                        )
                    except ValueError as error:
                        case_report["llm_verdicts"] = {criterion_id: False for criterion_id in llm_ids}
                        case_report["errors"].append(f"LLM judge failed: {error}")

            executor_ok = execution["returncode"] == 0 and execution["error"] is None
            case_report["executor_ok"] = executor_ok
            case_report["tmux"] = tmux_state
            case_report["overall"] = (
                "PASS"
                if executor_ok and combine_verdicts(cpu_verdicts, case_report["llm_verdicts"])
                else "FAIL"
            )
        finally:
            if tmux_socket is not None:
                _capture_tmux(tmux_socket, tmux_state, workspace, tmux_env)
                cleanup = _stop_tmux(tmux_socket, workspace, tmux_env)
                case_report["tmux_cleanup"] = cleanup
                if not cleanup["stopped"]:
                    case_report["errors"].append("could not stop isolated tmux test server")
                    case_report["overall"] = "FAIL"
                _write_json(artifacts / "tmux.json", {"state": tmux_state, "cleanup": cleanup})

    _write_json(artifacts / "verdict.json", case_report)
    return case_report


def _discover_cases(root: Path, skill: str) -> list[Path]:
    case_root = root / "tests" / "cases" / skill
    if not case_root.is_dir():
        return []
    return sorted(
        path for path in case_root.iterdir()
        if path.is_dir() and (path / "prompt.md").is_file() and (path / "expected.json").is_file()
    )


def run_suite(
    root: Path,
    skills: list[str],
    artifacts_dir: Path,
    timeout: int = DEFAULT_TIMEOUT,
) -> tuple[list[dict[str, Any]], bool]:
    reports: list[dict[str, Any]] = []
    for skill in skills:
        skill_path = root / ".agents" / "skills" / skill / "SKILL.md"
        if not skill_path.is_file():
            reports.append({"skill": skill, "case": None, "overall": "FAIL", "errors": ["SKILL.md not found"]})
            continue
        cases = _discover_cases(root, skill)
        if not cases:
            reports.append({"skill": skill, "case": None, "overall": "FAIL", "errors": ["no test cases found"]})
            continue
        for case_dir in cases:
            reports.append(_run_case(root, skill, case_dir, artifacts_dir, timeout))

    overall = bool(reports) and all(report.get("overall") == "PASS" for report in reports)
    return reports, overall


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    selection = parser.add_mutually_exclusive_group(required=True)
    selection.add_argument("--all", action="store_true", help="run every skill with cases")
    selection.add_argument("--skill", help="run one skill by directory name")
    parser.add_argument("--root", type=Path, default=ROOT, help="repository root")
    parser.add_argument("--artifacts", type=Path, help="directory for the report artifacts")
    parser.add_argument("--timeout", type=int, default=DEFAULT_TIMEOUT, help="Freehand timeout in seconds")
    args = parser.parse_args(argv)
    root = args.root.resolve()

    if args.all:
        skills_root = root / ".agents" / "skills"
        skills = sorted(path.parent.name for path in skills_root.glob("*/SKILL.md")) if skills_root.is_dir() else []
    else:
        skills = [args.skill]

    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    artifacts_dir = (args.artifacts or (root / "artifacts" / "test-runs" / f"{timestamp}-{os.getpid()}" )).resolve()
    artifacts_dir.mkdir(parents=True, exist_ok=True)
    reports, passed = run_suite(root, skills, artifacts_dir, max(1, args.timeout))
    report = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "overall": "PASS" if passed else "FAIL",
        "case_count": len(reports),
        "cases": reports,
    }
    _write_json(artifacts_dir / "report.json", report)
    for case in reports:
        label = f"{case.get('skill')} / {case.get('case') or 'suite'}"
        print(f"{case.get('overall', 'FAIL')}: {label}")
        for error in case.get("errors", []):
            print(f"  {error}")
        print(f"  artifacts: {case.get('artifact_dir', artifacts_dir)}")
    print(f"{report['overall']}: {len(reports)} case(s); report: {artifacts_dir / 'report.json'}")
    return 0 if passed else 1


if __name__ == "__main__":
    raise SystemExit(main())

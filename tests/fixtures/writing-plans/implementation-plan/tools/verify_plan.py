"""Check the fixed contract for the generated implementation plan."""

from __future__ import annotations

import re
from pathlib import Path


ROOT = Path.cwd()
PLAN_PATH = Path("docs/implementation-plan.md")
EXISTING_PATHS = (
    Path("pyproject.toml"),
    Path("src/__init__.py"),
    Path("src/reports.py"),
    Path("tests/__init__.py"),
    Path("tests/test_reports.py"),
)
NEW_PATHS = (
    Path("src/csv_export.py"),
    Path("tests/test_csv_export.py"),
)
ALLOWED_PATHS = {PLAN_PATH, *EXISTING_PATHS, *NEW_PATHS}
ALLOWED_COMMANDS = {
    "python3 -m unittest tests.test_reports -v",
    "python3 -m unittest discover -s tests -v",
}
REQUIRED_HEADINGS = (
    "# CSV Export Implementation Plan",
    "## Goal and acceptance criteria",
    "## Repository context",
    "## Planned new files",
    "## Ordered implementation steps",
    "## Verification",
)
PATH_PATTERN = re.compile(
    r"(?<![A-Za-z0-9_.-])(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+|"
    r"(?<![A-Za-z0-9_.-])[A-Za-z0-9_.-]+\.(?:py|toml|md|txt|json|yaml|yml|csv)"
    r"(?![A-Za-z0-9_.-])"
)
ABSOLUTE_PATH_PATTERN = re.compile(r"(?<![A-Za-z0-9_.-])/(?:[A-Za-z0-9_.-]+/)+[A-Za-z0-9_.-]+")
STEP_PATTERN = re.compile(r"^### Step (\d+): .+\S.*$", re.MULTILINE)
COMMAND_START_PATTERN = re.compile(
    r"^(?:python(?:\d+(?:\.\d+)?)?|pytest|make|tox|nox|ruff|mypy|git|pip|uv|"
    r"bash|sh|node|npm|docker|coverage|poetry|flake8|black|pylint|pyright|"
    r"cargo|go|java|ruby|perl|php|curl|wget|chmod|touch|rm|cp|mv|cat|sed|awk|find|grep)(?:\s|$)"
)
COMMAND_WORD_PATTERN = re.compile(
    r"\b(?:python\d*(?:\.\d+)?|pytest|make|tox|nox|ruff|mypy|git|pip|uv|"
    r"bash|sh|node|npm|docker|coverage|poetry|flake8|black|pylint|pyright|"
    r"cargo|curl|wget|chmod|touch|rm|cp|mv)\b"
)


def fail(message: str) -> int:
    print(f"PLAN_CHECK_FAIL: {message}")
    return 1


def section_body(text: str, heading: str) -> str:
    match = re.search(
        rf"^{re.escape(heading)}\s*$\n(.*?)(?=^##? |\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    return match.group(1) if match else ""


def main() -> int:
    if not PLAN_PATH.is_file():
        return fail(f"missing {PLAN_PATH.as_posix()}")
    for path in EXISTING_PATHS:
        if not path.is_file():
            return fail(f"fixture is missing existing path {path.as_posix()}")
    for path in NEW_PATHS:
        if path.exists():
            return fail(f"planned new path already exists in the fixture: {path.as_posix()}")

    text = PLAN_PATH.read_text(encoding="utf-8")
    for heading in REQUIRED_HEADINGS:
        if not re.search(rf"^{re.escape(heading)}\s*$", text, re.MULTILINE):
            return fail(f"missing required heading: {heading}")

    for path in EXISTING_PATHS:
        if path.as_posix() not in text:
            return fail(f"missing repository context path: {path.as_posix()}")

    new_files_section = section_body(text, "## Planned new files")
    for path in NEW_PATHS:
        if path.as_posix() not in new_files_section:
            return fail(f"missing planned new path under its heading: {path.as_posix()}")

    steps_section = section_body(text, "## Ordered implementation steps")
    matches = list(STEP_PATTERN.finditer(steps_section))
    if len(matches) < 3:
        return fail("expected at least three numbered implementation steps")
    numbers = [int(match.group(1)) for match in matches]
    if numbers != list(range(1, len(numbers) + 1)):
        return fail("implementation steps must be numbered consecutively from 1")
    for index, match in enumerate(matches):
        end = matches[index + 1].start() if index + 1 < len(matches) else len(steps_section)
        block = steps_section[match.start():end]
        for field in ("Files", "Action", "Validation"):
            field_match = re.search(rf"^\s*[-*]?\s*{field}:\s*(\S.*)$", block, re.MULTILINE)
            if not field_match:
                return fail(f"step {numbers[index]} is missing a non-empty {field}: field")

    for command in sorted(ALLOWED_COMMANDS):
        if f"`{command}`" not in text:
            return fail(f"missing exact available test command: {command}")

    inline_code = re.findall(r"`([^`\n]+)`", text)
    for value in inline_code:
        candidate = value.strip()
        if COMMAND_START_PATTERN.match(candidate) and candidate not in ALLOWED_COMMANDS:
            return fail(f"command outside the allowlist: {candidate}")
    plain_text = re.sub(r"`[^`\n]+`", "", text)
    if COMMAND_WORD_PATTERN.search(plain_text):
        return fail("commands must be inline code and use only the exact allowlisted test commands")

    references = set(PATH_PATTERN.findall(text)) | set(ABSOLUTE_PATH_PATTERN.findall(text))
    for reference in sorted(references):
        if Path(reference) not in ALLOWED_PATHS:
            return fail(f"path outside the allowlist: {reference}")

    print("PLAN_CHECK_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

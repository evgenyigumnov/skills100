#!/usr/bin/env python3
"""Validate skill frontmatter, word limits, and test-suite links."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path


WORD_LIMIT = 100


def frontmatter_error(text: str, expected_name: str) -> str | None:
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return "frontmatter must start with ---"
    try:
        end = next(index for index in range(1, len(lines)) if lines[index].strip() == "---")
    except StopIteration:
        return "frontmatter is missing its closing ---"

    fields: dict[str, str] = {}
    for line in lines[1:end]:
        match = re.match(r"^([A-Za-z][A-Za-z0-9_-]*):\s*(.*?)\s*$", line)
        if match:
            fields[match.group(1)] = match.group(2).strip().strip("\"'")

    if not fields.get("name"):
        return "frontmatter requires a non-empty name"
    if fields["name"] != expected_name:
        return f"frontmatter name must be {expected_name!r}"
    if not fields.get("description"):
        return "frontmatter requires a non-empty description"
    return None


def check_repository(root: Path) -> list[str]:
    errors: list[str] = []
    skills_dir = root / ".agents" / "skills"
    skills = sorted(skills_dir.glob("*/SKILL.md")) if skills_dir.is_dir() else []
    if not skills:
        return [f"no skills found under {skills_dir}"]

    for skill_path in skills:
        skill_name = skill_path.parent.name
        try:
            text = skill_path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as error:
            errors.append(f"{skill_path}: cannot read UTF-8 file ({error})")
            continue

        problem = frontmatter_error(text, skill_name)
        if problem:
            errors.append(f"{skill_path}: {problem}")

        word_count = len(text.split())
        if word_count > WORD_LIMIT:
            errors.append(
                f"{skill_path}: {word_count} words exceeds the {WORD_LIMIT}-word limit"
            )

        case_root = root / "tests" / "cases" / skill_name
        suites = [
            case_dir
            for case_dir in case_root.iterdir()
            if case_dir.is_dir()
            and (case_dir / "prompt.md").is_file()
            and (case_dir / "expected.json").is_file()
        ] if case_root.is_dir() else []
        if not suites:
            errors.append(
                f"{skill_path}: no test case with prompt.md and expected.json under {case_root}"
            )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parents[1],
        help="repository root (defaults to the directory containing this script's parent)",
    )
    args = parser.parse_args(argv)
    errors = check_repository(args.root.resolve())
    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1
    print(f"PASS: all skills are valid and at most {WORD_LIMIT} words")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

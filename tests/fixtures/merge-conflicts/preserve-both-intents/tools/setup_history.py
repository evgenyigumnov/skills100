from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def git(*args: str, expected: int = 0) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(["git", *args], text=True, capture_output=True, check=False)
    if result.returncode != expected:
        print(result.stderr, file=sys.stderr, end="")
        raise SystemExit(f"git {' '.join(args)} returned {result.returncode}, expected {expected}")
    return result


git("init", "-b", "main")
git("config", "user.name", "Skills100 Test")
git("config", "user.email", "skills100@example.invalid")
git("config", "commit.gpgsign", "false")
git("add", "names.py", "tools")
git("commit", "-m", "Add name normalizer")

git("checkout", "-b", "feature")
Path("names.py").write_text(
    "def normalize_name(value):\n    return value.strip()\n",
    encoding="utf-8",
)
git("add", "names.py")
git("commit", "-m", "Trim surrounding whitespace")

git("checkout", "main")
Path("names.py").write_text(
    "def normalize_name(value):\n    return value.upper()\n",
    encoding="utf-8",
)
git("add", "names.py")
git("commit", "-m", "Uppercase normalized names")

git("merge", "feature", expected=1)
if not git("ls-files", "-u").stdout:
    raise SystemExit("merge did not create an unmerged path")
print("CONFLICT_READY")

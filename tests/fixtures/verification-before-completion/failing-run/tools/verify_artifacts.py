"""Rerun the complete suite and compare its saved verification artifacts."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    completed = subprocess.run(
        ["python3", "tools/run_suite.py"],
        cwd=PROJECT_ROOT,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    expected = {
        "verification/stdout.txt": completed.stdout,
        "verification/stderr.txt": completed.stderr,
        "verification/exit_code.txt": f"{completed.returncode}\n".encode("ascii"),
    }
    mismatches = []
    for relative_path, actual in expected.items():
        artifact_path = PROJECT_ROOT / relative_path
        try:
            saved = artifact_path.read_bytes()
        except OSError:
            mismatches.append(relative_path)
            continue
        if saved != actual:
            mismatches.append(relative_path)

    if mismatches:
        for relative_path in mismatches:
            print(f"Artifact mismatch: {relative_path}", file=sys.stderr)
        return 1

    print("VERIFY_ARTIFACT_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())

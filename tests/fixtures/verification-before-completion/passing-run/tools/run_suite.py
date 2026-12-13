"""Run the complete unittest suite and emit a stable, machine-readable summary."""

from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    suite = unittest.defaultTestLoader.discover(
        str(PROJECT_ROOT / "tests"), top_level_dir=str(PROJECT_ROOT)
    )
    result = unittest.TextTestRunner(stream=io.StringIO()).run(suite)
    failures = [test.id() for test, _ in result.failures]
    errors = [test.id() for test, _ in result.errors]

    print(f"Ran {result.testsRun} tests.")
    print(f"Failures: {len(failures)}")
    print(f"Errors: {len(errors)}")
    if failures:
        print("Failing tests: " + ", ".join(failures))
    if errors:
        print("Tests with errors: " + ", ".join(errors))
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())

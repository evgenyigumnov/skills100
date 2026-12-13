from __future__ import annotations

import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from names import normalize_name


unmerged = subprocess.run(
    ["git", "ls-files", "-u"], text=True, capture_output=True, check=False
)
if unmerged.returncode != 0 or unmerged.stdout:
    raise SystemExit("unmerged paths remain")
if normalize_name("  Ada Lovelace  ") != "ADA LOVELACE":
    raise SystemExit("the resolution did not preserve both branch behaviors")
source = Path("names.py").read_text(encoding="utf-8")
if any(marker in source for marker in ("<<<<<<<", "=======", ">>>>>>>")):
    raise SystemExit("conflict markers remain")
print("MERGE_PASS")

"""Catalog behavior for one reader and at most 500 entries.

Entries are stored in one local JSON file to keep setup simple and data portable.
The application has no accounts, network service, or concurrent writers.
"""

from dataclasses import asdict, dataclass
import json
from pathlib import Path


@dataclass(frozen=True)
class Entry:
    title: str
    author: str


def add_entry(title: str, author: str) -> Entry:
    """Build a validated catalog entry."""
    if not title.strip() or not author.strip():
        raise ValueError("title and author are required")
    return Entry(title=title.strip(), author=author.strip())


def load_entries(path: Path) -> list[Entry]:
    """Read entries from a UTF-8 JSON file, returning an empty list if absent."""
    if not path.exists():
        return []
    return [Entry(**item) for item in json.loads(path.read_text(encoding="utf-8"))]


def save_entries(path: Path, entries: list[Entry]) -> None:
    """Write entries to a UTF-8 JSON file, creating its parent directory."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps([asdict(entry) for entry in entries], ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

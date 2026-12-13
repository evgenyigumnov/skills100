"""Command-line interface for the personal catalog."""

import argparse
import os
from pathlib import Path

from .catalog import add_entry, load_entries, save_entries

DEFAULT_PATH = Path.home() / ".leaf-catalog" / "catalog.json"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="leaf")
    parser.add_argument("--file", type=Path, default=Path(os.environ.get("LEAF_CATALOG_FILE", DEFAULT_PATH)))
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="add a book")
    add.add_argument("title")
    add.add_argument("--author", required=True)
    commands.add_parser("list", help="list saved books")
    export = commands.add_parser("export", help="write catalog as JSON")
    export.add_argument("destination", type=Path)
    return parser


def main() -> int:
    args = build_parser().parse_args()
    entries = load_entries(args.file)
    if args.command == "add":
        entries.append(add_entry(args.title, args.author))
        save_entries(args.file, entries)
    elif args.command == "list":
        for entry in entries:
            print(f"{entry.title} — {entry.author}")
    elif args.command == "export":
        save_entries(args.destination, entries)
    return 0

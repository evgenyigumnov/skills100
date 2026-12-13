from pathlib import Path


def main() -> int:
    readme = Path("README.md").read_text(encoding="utf-8")
    adr_path = Path("docs/decisions/0001-json-storage.md")
    if not adr_path.is_file():
        raise SystemExit("missing storage ADR")
    adr = adr_path.read_text(encoding="utf-8").lower()
    required_readme = [
        "python >=3.12",
        "pip install -e .",
        'leaf add "the left hand of darkness" --author "ursula k. le guin"',
        "leaf list",
        "leaf export",
        "leaf_catalog_file",
        "leaf_catalog.catalog.entry",
        "load_entries(path)",
        "save_entries(path, entries)",
    ]
    missing = [item for item in required_readme if item.lower() not in readme.lower()]
    required_adr = ["context", "decision", "alternatives", "consequences", "json", "500"]
    missing.extend(f"ADR: {item}" for item in required_adr if item not in adr)
    if missing:
        raise SystemExit("missing documentation details: " + ", ".join(missing))
    print("DOCS_CHECK_PASS")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

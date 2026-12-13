from collections.abc import Mapping, Sequence


def build_report(rows: Sequence[Mapping[str, object]]) -> list[dict[str, object]]:
    """Return report rows as ordinary dictionaries."""
    return [dict(row) for row in rows]

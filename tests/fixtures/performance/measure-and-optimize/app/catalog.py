def matching_items(catalog, requested):
    """Return catalog entries also present in requested, preserving order and duplicates."""
    matches = []
    for item in catalog:
        if item in requested:
            matches.append(item)
    return matches

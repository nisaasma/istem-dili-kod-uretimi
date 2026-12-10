def remove_duplicates(items: list) -> list:
    """Return a new list with duplicates removed, keeping the order of first appearance.

    The input list is not modified. Unhashable elements (e.g. lists, dicts)
    are supported.

    Raises:
        TypeError: If `items` is not a list.
    """
    if not isinstance(items, list):
        raise TypeError(f"Expected a list, got {type(items).__name__}")

    result = []
    seen_hashable = set()
    seen_unhashable = []

    for item in items:
        try:
            if item in seen_hashable:
                continue
            seen_hashable.add(item)
        except TypeError:
            # Unhashable item: fall back to an equality check against a list
            if item in seen_unhashable:
                continue
            seen_unhashable.append(item)
        result.append(item)

    return result
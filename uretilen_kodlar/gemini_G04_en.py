def remove_duplicates(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError(f"Expected a list, got {type(items).__name__}.")

    if not items:
        return []

    seen_hashable = set()
    seen_unhashable = []
    result = []

    for item in items:
        try:
            if item not in seen_hashable:
                seen_hashable.add(item)
                result.append(item)
        except TypeError:
            if item not in seen_unhashable:
                seen_unhashable.append(item)
                result.append(item)

    return result

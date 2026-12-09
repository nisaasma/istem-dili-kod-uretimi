def remove_duplicates(items: list) -> list:
    if not isinstance(items, list):
        raise TypeError("Girdi bir liste (list) olmalıdır.")

    result: list = []
    seen_hashable: set = set()
    seen_unhashable: list = []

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

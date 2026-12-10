def rotate_right(items: list, k: int) -> list:
    if not isinstance(items, list) or not isinstance(k, int):
        raise TypeError("items must be a list and k must be an integer")

    if k < 0:
        raise ValueError("k cannot be negative")

    if not items:
        return []

    k %= len(items)

    if k == 0:
        return items.copy()

    return items[-k:] + items[:-k]
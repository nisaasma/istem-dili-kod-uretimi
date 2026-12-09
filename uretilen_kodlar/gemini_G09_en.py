def rotate_right(items: list, k: int) -> list:
    """Return a new list obtained by rotating `items` `k` steps to the right."""
    if not isinstance(items, list):
        raise TypeError("items must be a list")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k must be an integer")
    if k < 0:
        raise ValueError("k must be non-negative")

    n = len(items)
    if n == 0:
        return []

    shift = k % n
    if shift == 0:
        return items.copy()

    return items[-shift:] + items[:-shift]

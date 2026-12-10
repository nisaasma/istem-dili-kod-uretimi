def rotate_right(items: list, k: int) -> list:
    """Return a new list with `items` rotated `k` steps to the right.

    In each step, the last element moves to the front.
    Example: rotate_right([1, 2, 3, 4, 5], 2) -> [4, 5, 1, 2, 3]

    Raises:
        TypeError: if `items` is not a list or `k` is not an integer.
        ValueError: if `k` is negative.
    """
    if not isinstance(items, list):
        raise TypeError("items must be a list")
    # bool is a subclass of int, so reject it explicitly
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an integer")
    if k < 0:
        raise ValueError("k must be non-negative")

    n = len(items)
    if n == 0:
        return []

    k %= n
    if k == 0:
        return items[:]  # return a copy, never the original list
    return items[-k:] + items[:-k]
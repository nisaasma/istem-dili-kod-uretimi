def rotate_right(items: list, k: int) -> list:
    if not isinstance(items, list):
        raise TypeError("items bir liste olmalıdır.")
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k bir tam sayı olmalıdır.")
    if k < 0:
        raise ValueError("k negatif olamaz.")

    n = len(items)
    if n == 0:
        return []

    shift = k % n
    if shift == 0:
        return items.copy()

    return items[-shift:] + items[:-shift]

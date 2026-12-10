def rotate_right(items: list, k: int) -> list:
    if not isinstance(items, list):
        raise TypeError("items bir liste olmalıdır.")

    if not isinstance(k, int):
        raise TypeError("k bir tam sayı olmalıdır.")

    if k < 0:
        raise ValueError("k negatif olamaz.")

    if not items:
        return []

    k %= len(items)

    if k == 0:
        return items.copy()

    return items[-k:] + items[:-k]
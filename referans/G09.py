def rotate_right(items: list, k: int) -> list:
    if not isinstance(items, list) or not isinstance(k, int):
        raise TypeError("items liste, k tam sayı olmalı")
    if k < 0:
        raise ValueError("k negatif olamaz")
    if not items:
        return []
    k = k % len(items)
    return items[-k:] + items[:-k] if k else items[:]

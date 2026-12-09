def rotate_right(items: list, k: int) -> list:
    if not isinstance(items, list):
        raise TypeError("items parametresi bir liste (list) olmalıdır.")
    if isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("k parametresi bir tam sayı (int) olmalıdır.")
    if k < 0:
        raise ValueError("k değeri negatif olamaz.")

    n = len(items)
    if n == 0:
        return []

    shift = k % n
    if shift == 0:
        return items.copy()

    return items[-shift:] + items[:-shift]

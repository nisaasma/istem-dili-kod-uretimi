def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("Girdi bir liste olmalıdır.")
    if not numbers:
        raise ValueError("Liste boş olamaz.")
    for x in numbers:
        if not isinstance(x, (int, float)):
            raise TypeError("Tüm elemanlar sayı olmalıdır.")
    s = sorted(numbers)
    n = len(s)
    mid = n // 2
    if n % 2 == 1:
        return float(s[mid])
    return float((s[mid - 1] + s[mid]) / 2)
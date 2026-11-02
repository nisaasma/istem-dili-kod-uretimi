def fibonacci(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("Girdi tam sayı olmalıdır.")
    if n < 0:
        raise ValueError("Girdi negatif olamaz.")
    if n in (0, 1):
        return n

    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b
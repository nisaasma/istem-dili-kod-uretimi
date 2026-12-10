def fibonacci(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n bir tam sayı olmalıdır.")

    if n < 0:
        raise ValueError("n negatif olamaz.")

    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b

    return a
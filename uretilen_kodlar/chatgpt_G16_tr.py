def factorial(n: int) -> int:
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n bir tam sayı olmalıdır.")

    if n < 0:
        raise ValueError("n negatif olamaz.")

    result = 1
    for i in range(2, n + 1):
        result *= i

    return result
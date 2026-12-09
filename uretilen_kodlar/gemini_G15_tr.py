def digit_sum(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n bir tam sayı (int) olmalıdır.")

    total = 0
    num = abs(n)

    while num > 0:
        total += num % 10
        num //= 10

    return total

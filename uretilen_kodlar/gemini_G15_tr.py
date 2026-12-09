def digit_sum(n: int) -> int:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n bir tam sayı olmalıdır.")

    total = 0
    current = abs(n)

    while current > 0:
        total += current % 10
        current //= 10

    return total

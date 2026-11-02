def digit_sum(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("Girdi tam sayı olmalıdır.")
    return sum(int(d) for d in str(abs(n)))
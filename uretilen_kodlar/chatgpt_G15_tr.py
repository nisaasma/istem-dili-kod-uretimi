def digit_sum(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("n bir tam sayı olmalıdır.")

    return sum(int(digit) for digit in str(abs(n)))
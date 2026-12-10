def digit_sum(n: int) -> int:
    if not isinstance(n, int):
        raise TypeError("n must be an integer")

    return sum(int(digit) for digit in str(abs(n)))
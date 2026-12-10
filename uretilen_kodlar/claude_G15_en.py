def digit_sum(n: int) -> int:
    """Return the sum of the decimal digits of n, ignoring any negative sign.

    Raises:
        TypeError: if n is not an integer.
    """
    # bool is a subclass of int, so it's rejected explicitly
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"digit_sum() expects an int, got {type(n).__name__}")

    n = abs(n)
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total
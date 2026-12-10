def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed).

    fibonacci(0) == 0, fibonacci(1) == 1, fibonacci(2) == 1, ...

    Raises:
        TypeError: if n is not an integer.
        ValueError: if n is negative.
    """
    # bool is a subclass of int, so reject it explicitly
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n must be an integer, got {type(n).__name__}")
    if n < 0:
        raise ValueError(f"n must be non-negative, got {n}")

    # Fast doubling, applied iteratively over the bits of n:
    #   F(2k)   = F(k) * (2*F(k+1) - F(k))
    #   F(2k+1) = F(k)^2 + F(k+1)^2
    a, b = 0, 1  # (F(k), F(k+1)), starting at k = 0
    for bit in bin(n)[2:]:
        c = a * (2 * b - a)  # F(2k)
        d = a * a + b * b    # F(2k+1)
        if bit == "1":
            a, b = d, c + d  # k -> 2k + 1
        else:
            a, b = c, d      # k -> 2k
    return a
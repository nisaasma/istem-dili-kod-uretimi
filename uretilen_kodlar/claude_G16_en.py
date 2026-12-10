def factorial(n: int) -> int:
    """Return the factorial of a non-negative integer n.

    Raises:
        TypeError: If n is not an integer (bool is rejected too).
        ValueError: If n is negative.
    """
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"n must be an integer, got {type(n).__name__}")
    if n < 0:
        raise ValueError("n must be non-negative")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
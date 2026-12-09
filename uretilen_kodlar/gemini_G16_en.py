def factorial(n: int) -> int:
    """Calculate the factorial of a non-negative integer n."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input n must be an integer.")
    if n < 0:
        raise ValueError("Input n must be a non-negative integer.")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result

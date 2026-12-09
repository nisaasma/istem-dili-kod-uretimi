def primes_up_to(n: int) -> list[int]:
    """Return all prime numbers less than or equal to n in ascending order."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")

    if n < 2:
        return []

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = bytearray([0, 0])

    limit = int(n**0.5)
    for num in range(2, limit + 1):
        if is_prime[num]:
            start = num * num
            step = num
            count = ((n - start) // step) + 1
            is_prime[start : n + 1 : step] = bytearray(count)

    return [i for i in range(2, n + 1) if is_prime[i]]

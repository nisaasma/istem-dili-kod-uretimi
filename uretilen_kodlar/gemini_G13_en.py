import math


def primes_up_to(n: int) -> list[int]:
    """Return all prime numbers less than or equal to n in ascending order."""
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("n must be an integer")

    if n < 2:
        return []

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = bytearray([0, 0])

    limit = math.isqrt(n)
    for p in range(2, limit + 1):
        if is_prime[p]:
            start = p * p
            # Mark multiples of p starting at p*p as composite
            is_prime[start : n + 1 : p] = bytearray(((n - start) // p) + 1)

    return [i for i, prime in enumerate(is_prime) if prime]

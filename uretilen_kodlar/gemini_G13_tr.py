def primes_up_to(n: int) -> list[int]:
    """Return a sorted list of all prime numbers less than or equal to n."""
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError("n must be an integer.")

    if n < 2:
        return []

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0:2] = bytearray([0, 0])

    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            start = i * i
            step = i
            is_prime[start : n + 1 : step] = bytearray(
                (n - start) // step + 1
            )

    return [num for num, prime in enumerate(is_prime) if prime]

def primes_up_to(n: int) -> list[int]:
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError("Input n must be an integer.")
    if n < 2:
        return []

    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = 0
    is_prime[1] = 0

    limit = int(n**0.5)
    for p in range(2, limit + 1):
        if is_prime[p]:
            start = p * p
            step = p
            count = ((n - start) // step) + 1
            is_prime[start : n + 1 : step] = bytearray(count)

    return [i for i, prime in enumerate(is_prime) if prime]

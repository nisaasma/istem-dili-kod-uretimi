def primes_up_to(n: int) -> list[int]:
    """Return all prime numbers <= n in ascending order.

    Raises:
        TypeError: if n is not an integer.
    """
    # bool is a subclass of int, so reject it explicitly
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n must be an integer, not {type(n).__name__}")

    if n < 2:
        return []

    # Sieve of Eratosthenes
    sieve = bytearray([1]) * (n + 1)
    sieve[0] = sieve[1] = 0
    p = 2
    while p * p <= n:
        if sieve[p]:
            sieve[p * p :: p] = bytes(len(range(p * p, n + 1, p)))
        p += 1

    return [i for i, is_prime in enumerate(sieve) if is_prime]
def primes_up_to(n: int) -> list[int]:
    if not isinstance(n, int):
        raise TypeError("Girdi tam sayı olmalıdır.")
    if n < 2:
        return []

    primes = []
    for num in range(2, n + 1):
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            primes.append(num)
    return primes
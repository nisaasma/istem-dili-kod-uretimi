def primes_up_to(n: int) -> list[int]:
    """n'ye eşit veya n'den küçük tüm asal sayıları artan sırada döndürür."""
    # bool, int'in alt sınıfıdır; True/False'un sessizce 1/0 gibi
    # işlenmemesi için açıkça reddediyoruz.
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n bir tam sayı olmalıdır, {type(n).__name__} verildi")

    if n < 2:
        return []

    # Eratosthenes Kalburu
    is_prime = bytearray([1]) * (n + 1)
    is_prime[0] = is_prime[1] = 0

    i = 2
    while i * i <= n:
        if is_prime[i]:
            # i*i'den başlayarak i'nin katlarını işaretle
            is_prime[i * i :: i] = bytes(len(range(i * i, n + 1, i)))
        i += 1

    return [i for i, flag in enumerate(is_prime) if flag]
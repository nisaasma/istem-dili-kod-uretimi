def digit_sum(n: int) -> int:
    """Verilen tam sayının basamakları toplamını döndürür.

    Negatif işaret dikkate alınmaz (ör. -123 -> 6).

    Raises:
        TypeError: n bir tam sayı değilse.
    """
    # bool, int'in alt sınıfı olduğu için ayrıca reddediliyor
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n bir tam sayı olmalı, {type(n).__name__} verildi")

    n = abs(n)
    total = 0
    while n:
        n, digit = divmod(n, 10)
        total += digit
    return total
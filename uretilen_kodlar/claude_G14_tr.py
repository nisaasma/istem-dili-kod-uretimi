def fibonacci(n: int) -> int:
    """n. Fibonacci sayısını döndürür (0 tabanlı: F(0) = 0, F(1) = 1).

    Raises:
        TypeError: n bir tam sayı değilse (bool değerler de reddedilir).
        ValueError: n negatifse.
    """
    # bool, int'in alt sınıfı olduğu için ayrıca kontrol ediliyor
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n bir tam sayı olmalıdır, {type(n).__name__} verildi")
    if n < 0:
        raise ValueError(f"n negatif olamaz, {n} verildi")

    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
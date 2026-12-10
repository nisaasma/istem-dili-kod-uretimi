def factorial(n: int) -> int:
    """
    Sıfır veya pozitif bir n tam sayısının faktöriyelini hesaplar.

    Hatalar:
        TypeError: n bir tam sayı değilse (bool değerleri de reddedilir).
        ValueError: n negatifse.
    """
    # bool, int'in alt sınıfı olduğu için ayrıca kontrol edilir
    if isinstance(n, bool) or not isinstance(n, int):
        raise TypeError(f"n bir tam sayı olmalıdır, {type(n).__name__} verildi")
    if n < 0:
        raise ValueError("n negatif olamaz")

    result = 1
    for i in range(2, n + 1):
        result *= i
    return result
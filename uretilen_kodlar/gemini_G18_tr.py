def find_median(numbers: list[float]) -> float:
    """Boş olmayan bir sayısal listenin medyanını döndürür."""
    if not isinstance(numbers, list):
        raise TypeError("numbers bir liste olmalıdır.")

    if len(numbers) == 0:
        raise ValueError("numbers listesi boş olamaz.")

    # Python'da bool türü int'ten türediği için (isinstance(True, int) == True)
    # bool değerleri sayısal olmayan değer olarak ele alıyoruz.
    for item in numbers:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError("Liste yalnızca sayısal (int veya float) değerler içermelidir.")

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 1:
        return float(sorted_numbers[mid])

    return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2.0

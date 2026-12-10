from numbers import Real


def find_median(numbers: list[float]) -> float:
    """Boş olmayan bir sayı listesinin medyanını döndürür.

    Args:
        numbers: Sayılardan (int veya float) oluşan liste.

    Returns:
        Listenin medyanı (float olarak).

    Raises:
        TypeError: numbers bir liste değilse veya sayısal olmayan
            bir değer içeriyorsa.
        ValueError: Liste boşsa.
    """
    if not isinstance(numbers, list):
        raise TypeError(
            f"numbers bir liste olmalı, {type(numbers).__name__} verildi."
        )

    if len(numbers) == 0:
        raise ValueError("Boş bir listenin medyanı hesaplanamaz.")

    for i, value in enumerate(numbers):
        # bool, int'in alt sınıfıdır; burada sayı olarak kabul edilmez.
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(
                f"{i}. indeksteki değer sayısal değil: {value!r} "
                f"({type(value).__name__})"
            )

    sorted_numbers = sorted(numbers)  # Orijinal liste değiştirilmez
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 1:
        return float(sorted_numbers[mid])
    return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2.0
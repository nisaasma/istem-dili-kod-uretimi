def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Girdi bir liste (list) olmalıdır.")

    largest: int | None = None
    second: int | None = None

    for item in numbers:
        # Python'da bool, int'in alt sınıfıdır; yalnızca tam sayıları kabul edelim
        if isinstance(item, bool) or not isinstance(item, int):
            raise TypeError("Liste yalnızca tam sayılar (int) içermelidir.")

        if largest is None or item > largest:
            second = largest
            largest = item
        elif item != largest and (second is None or item > second):
            second = item

    if second is None:
        raise ValueError("Listede birbirinden farklı en az iki sayı olmalıdır.")

    return second

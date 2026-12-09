def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    largest: int | None = None
    second: int | None = None

    for item in numbers:
        # Python'da bool sınıfı int'ten türediği için True/False değerlerini hariç tutuyoruz
        if isinstance(item, bool) or not isinstance(item, int):
            raise TypeError("Liste yalnızca tam sayılardan oluşmalıdır.")

        if largest is None or item > largest:
            second = largest
            largest = item
        elif item != largest and (second is None or item > second):
            second = item

    if second is None:
        raise ValueError("Listede birbirinden farklı en az iki sayı bulunmalıdır.")

    return second

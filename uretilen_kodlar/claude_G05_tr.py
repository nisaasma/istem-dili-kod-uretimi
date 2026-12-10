def second_largest(numbers: list) -> int:
    """
    Listedeki birbirinden farklı tam sayılar arasında en büyük ikinci sayıyı döndürür.
    Tekrar eden değerler yalnızca bir kez sayılır.

    Raises:
        TypeError: Girdi bir liste değilse.
        ValueError: Listede birbirinden farklı ikiden az sayı varsa.
    """
    if not isinstance(numbers, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    largest = None
    second = None

    for n in numbers:
        if largest is None:
            largest = n
        elif n > largest:
            second, largest = largest, n
        elif n != largest and (second is None or n > second):
            second = n

    if second is None:
        raise ValueError("Listede birbirinden farklı en az iki sayı olmalıdır.")

    return second
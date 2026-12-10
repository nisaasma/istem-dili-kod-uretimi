def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    unique_numbers = set(numbers)

    if len(unique_numbers) < 2:
        raise ValueError("Listede birbirinden farklı en az iki sayı bulunmalıdır.")

    return sorted(unique_numbers)[-2]
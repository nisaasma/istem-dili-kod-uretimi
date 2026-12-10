def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("numbers bir liste olmalıdır.")

    if not numbers:
        raise ValueError("Liste boş olamaz.")

    if any(not isinstance(n, (int, float)) for n in numbers):
        raise TypeError("Liste yalnızca sayısal değerler içermelidir.")

    sorted_numbers = sorted(numbers)
    length = len(sorted_numbers)
    middle = length // 2

    if length % 2 == 1:
        return float(sorted_numbers[middle])

    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
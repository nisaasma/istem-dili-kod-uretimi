def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("numbers must be a list")

    if not all(isinstance(n, (int, float)) and not isinstance(n, bool) for n in numbers):
        raise TypeError("numbers must contain only numeric values")

    if not numbers:
        raise ValueError("numbers must not be empty")

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    middle = n // 2

    if n % 2 == 1:
        return float(sorted_numbers[middle])

    return (sorted_numbers[middle - 1] + sorted_numbers[middle]) / 2
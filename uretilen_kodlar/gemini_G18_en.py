import math


def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("numbers must be a list")

    if len(numbers) == 0:
        raise ValueError("numbers must not be empty")

    for value in numbers:
        # Exclude booleans since bool is a subclass of int in Python
        if isinstance(value, bool) or not isinstance(value, (int, float)) or math.isnan(value):
            raise TypeError("numbers must contain only numeric values")

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 1:
        return float(sorted_numbers[mid])

    return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2.0

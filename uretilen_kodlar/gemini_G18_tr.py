def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("numbers must be a list.")

    if len(numbers) == 0:
        raise ValueError("numbers must not be empty.")

    for item in numbers:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError("numbers must contain only numeric values.")

    sorted_numbers = sorted(numbers)
    n = len(sorted_numbers)
    mid = n // 2

    if n % 2 == 1:
        return float(sorted_numbers[mid])

    return (sorted_numbers[mid - 1] + sorted_numbers[mid]) / 2.0

def find_median(numbers: list[float]) -> float:
    if not isinstance(numbers, list):
        raise TypeError("Expected 'numbers' to be a list.")

    if len(numbers) == 0:
        raise ValueError("'numbers' must not be empty.")

    for item in numbers:
        if isinstance(item, bool) or not isinstance(item, (int, float)):
            raise TypeError(f"All elements must be numeric; got {type(item).__name__}.")

    sorted_nums = sorted(numbers)
    mid = len(sorted_nums) // 2

    if len(sorted_nums) % 2 == 1:
        return float(sorted_nums[mid])

    return (sorted_nums[mid - 1] + sorted_nums[mid]) / 2.0

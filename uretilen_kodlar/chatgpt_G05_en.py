def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Input must be a list")

    distinct_numbers = set(numbers)

    if len(distinct_numbers) < 2:
        raise ValueError("List must contain at least two distinct numbers")

    return sorted(distinct_numbers)[-2]
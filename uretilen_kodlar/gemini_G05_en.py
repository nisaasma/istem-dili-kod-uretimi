def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Expected 'numbers' to be a list.")

    largest: int | None = None
    second: int | None = None

    for num in numbers:
        if isinstance(num, bool) or not isinstance(num, int):
            raise TypeError("All elements in 'numbers' must be integers.")

        if largest is None or num > largest:
            if num != largest:
                second = largest
                largest = num
        elif num != largest and (second is None or num > second):
            second = num

    if second is None:
        raise ValueError("List must contain at least two distinct integers.")

    return second

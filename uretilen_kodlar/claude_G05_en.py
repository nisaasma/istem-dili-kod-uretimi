def second_largest(numbers: list) -> int:
    """Return the second largest distinct integer in ``numbers``.

    Repeated values are counted once, so second_largest([5, 5, 3]) == 3.

    Raises:
        TypeError: if ``numbers`` is not a list.
        ValueError: if ``numbers`` has fewer than two distinct values.
    """
    if not isinstance(numbers, list):
        raise TypeError(f"Expected a list, got {type(numbers).__name__}")

    largest = second = None
    for n in numbers:
        if largest is None or n > largest:
            largest, second = n, largest
        elif n != largest and (second is None or n > second):
            second = n

    if second is None:
        raise ValueError("List must contain at least two distinct numbers")

    return second
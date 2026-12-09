def second_largest(numbers: list) -> int:
    if not isinstance(numbers, list):
        raise TypeError("Expected a list of integers.")

    first: int | None = None
    second: int | None = None

    for value in numbers:
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("All elements in numbers must be integers.")

        if first is None or value > first:
            if value != first:
                second = first
                first = value
        elif value != first and (second is None or value > second):
            second = value

    if second is None:
        raise ValueError("List must contain at least two distinct integers.")

    return second

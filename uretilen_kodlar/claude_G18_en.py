from numbers import Real


def find_median(numbers: list[float]) -> float:
    """Return the median of a non-empty list of numbers.

    Raises:
        TypeError: if `numbers` is not a list or contains non-numeric values.
        ValueError: if `numbers` is empty.
    """
    if not isinstance(numbers, list):
        raise TypeError(f"numbers must be a list, not {type(numbers).__name__}")

    if not numbers:
        raise ValueError("cannot compute the median of an empty list")

    for i, value in enumerate(numbers):
        # bool is a subclass of int, so it has to be excluded explicitly.
        if isinstance(value, bool) or not isinstance(value, Real):
            raise TypeError(
                f"element at index {i} is not numeric: {value!r} "
                f"({type(value).__name__})"
            )

    ordered = sorted(numbers)
    n = len(ordered)
    mid = n // 2

    if n % 2 == 1:
        return float(ordered[mid])
    return (ordered[mid - 1] + ordered[mid]) / 2.0
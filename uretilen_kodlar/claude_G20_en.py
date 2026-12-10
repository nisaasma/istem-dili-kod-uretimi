def binary_search(arr: list[int], target: int) -> int:
    """
    Search for target in a sorted list of integers using binary search.

    Args:
        arr: A list of integers sorted in ascending order.
        target: The integer to search for.

    Returns:
        The index of target in arr if found, otherwise -1.

    Raises:
        TypeError: If arr is not a list, if any element of arr is not an int,
                   or if target is not an int. (bool is rejected even though
                   it is a subclass of int.)
    """
    # Validate input types
    if not isinstance(arr, list):
        raise TypeError(f"arr must be a list, got {type(arr).__name__}")
    if not isinstance(target, int) or isinstance(target, bool):
        raise TypeError(f"target must be an int, got {type(target).__name__}")
    for i, item in enumerate(arr):
        if not isinstance(item, int) or isinstance(item, bool):
            raise TypeError(
                f"arr must contain only ints; element at index {i} "
                f"is {type(item).__name__}"
            )

    low, high = 0, len(arr) - 1
    while low <= high:
        mid = (low + high) // 2
        mid_val = arr[mid]
        if mid_val == target:
            return mid
        elif mid_val < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([], 1) == -1
    assert binary_search([42], 42) == 0

    for bad_args in [("not a list", 1), ([1, 2, 3], "2"), ([1, "2", 3], 2), ([1, 2], True)]:
        try:
            binary_search(*bad_args)
        except TypeError:
            pass
        else:
            raise AssertionError(f"TypeError not raised for {bad_args}")

    print("All tests passed.")
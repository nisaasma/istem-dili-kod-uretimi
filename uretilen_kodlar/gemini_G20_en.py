def binary_search(arr: list[int], target: int) -> int:
    """Search for `target` in a sorted list of integers `arr` using binary search.

    Returns the index of `target` if found, otherwise -1.
    Raises a `TypeError` if `arr` is not a list of integers (excluding booleans)
    or `target` is not an integer (excluding booleans).
    """
    if isinstance(target, bool) or not isinstance(target, int):
        raise TypeError("target must be an int")

    if not isinstance(arr, list) or any(
        isinstance(item, bool) or not isinstance(item, int) for item in arr
    ):
        raise TypeError("arr must be a list of int")

    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        if arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

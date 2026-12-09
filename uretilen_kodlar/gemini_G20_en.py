def binary_search(arr: list[int], target: int) -> int:
    if not isinstance(arr, list):
        raise TypeError("arr must be a list of integers.")
    if not isinstance(target, int) or isinstance(target, bool):
        raise TypeError("target must be an int.")
    for item in arr:
        if not isinstance(item, int) or isinstance(item, bool):
            raise TypeError("All elements in arr must be int.")

    left, right = 0, len(arr) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1

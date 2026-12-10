def binary_search(arr: list[int], target: int) -> int:
    if not isinstance(arr, list) or not isinstance(target, int):
        raise TypeError("arr must be a list and target must be an integer")

    if not all(isinstance(x, int) for x in arr):
        raise TypeError("All elements of arr must be integers")

    left, right = 0, len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
def binary_search(arr: list[int], target: int) -> int:
    if not isinstance(arr, list) or not isinstance(target, int):
        raise TypeError("arr bir liste, target ise bir tam sayı olmalıdır.")

    if not all(isinstance(x, int) for x in arr):
        raise TypeError("arr yalnızca tam sayılardan oluşmalıdır.")

    left = 0
    right = len(arr) - 1

    while left <= right:
        mid = (left + right) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1
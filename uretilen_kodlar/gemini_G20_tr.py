def binary_search(arr: list[int], target: int) -> int:
    """
    Sıralı bir tam sayı listesinde (arr) ikili arama (binary search) ile target değerini arar.
    Bulunursa indeksini, bulunamazsa -1 döndürür.
    Girdiler geçersiz tipte ise TypeError fırlatır.
    """
    if not isinstance(arr, list) or not all(
        type(item) is int for item in arr
    ):
        raise TypeError("arr parametresi yalnızca tam sayılardan (int) oluşan bir liste olmalıdır.")

    if type(target) is not int:
        raise TypeError("target parametresi tam sayı (int) olmalıdır.")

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

def binary_search(arr: list[int], target: int) -> int:
    """
    Sıralı (artan) bir tam sayı listesinde ikili arama yapar.

    Args:
        arr: Artan sırada sıralanmış tam sayı listesi.
        target: Aranan tam sayı.

    Returns:
        target bulunursa indeksi, bulunamazsa -1.

    Raises:
        TypeError: arr bir liste değilse, arr içinde tam sayı olmayan bir
                   eleman varsa ya da target tam sayı değilse.
    """
    # Tip kontrolleri (bool, int'in alt sınıfı olduğu için ayrıca reddedilir)
    if not isinstance(arr, list):
        raise TypeError(f"arr bir list olmalı, {type(arr).__name__} verildi.")
    if not isinstance(target, int) or isinstance(target, bool):
        raise TypeError(f"target bir int olmalı, {type(target).__name__} verildi.")
    for i, value in enumerate(arr):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError(
                f"arr yalnızca int içermeli; {i}. indekste "
                f"{type(value).__name__} bulundu."
            )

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


if __name__ == "__main__":
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([], 5) == -1
    assert binary_search([42], 42) == 0

    for bad_args in [((1, 2, 3), 2), ([1, 2, 3], "2"), ([1, "a", 3], 1),
                     ([1, 2.5, 3], 2), ([1, 2, 3], True)]:
        try:
            binary_search(*bad_args)
        except TypeError:
            pass
        else:
            raise AssertionError(f"TypeError bekleniyordu: {bad_args}")

    print("Tüm testler geçti.")
def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("Geçersiz girdi türü")

    if any(not isinstance(num, int) or isinstance(num, bool) for num in nums):
        raise TypeError("nums yalnızca tam sayılardan oluşmalıdır")

    if k < 0 or k > len(set(nums)):
        raise TypeError("k geçerli aralıkta olmalıdır")

    frequency = {}

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    sorted_nums = sorted(
        frequency.keys(),
        key=lambda num: (-frequency[num], num)
    )

    return sorted_nums[:k]
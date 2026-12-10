def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or not all(type(n) is int for n in nums):
        raise TypeError("nums must be a list of integers")

    if type(k) is not int:
        raise TypeError("k must be an integer")

    if k < 0 or k > len(set(nums)):
        raise TypeError("k must be between 0 and the number of unique elements")

    frequency = {}

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    sorted_nums = sorted(frequency, key=lambda num: (-frequency[num], num))

    return sorted_nums[:k]
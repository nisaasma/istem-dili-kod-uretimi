from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or isinstance(k, bool) or not isinstance(k, int):
        raise TypeError("nums must be a list of ints and k must be an int.")

    for item in nums:
        if isinstance(item, bool) or not isinstance(item, int):
            raise TypeError("All elements in nums must be integers.")

    if k < 0:
        raise ValueError("k must be non-negative.")

    if k == 0 or not nums:
        return []

    counts = Counter(nums)
    # Sort by descending frequency (-count), then ascending value (num)
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return [num for num, _ in ranked[:k]]

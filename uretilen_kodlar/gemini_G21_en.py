from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or any(
        not isinstance(x, int) or isinstance(x, bool) for x in nums
    ):
        raise TypeError("nums must be a list of integers")

    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an integer")

    if k < 0:
        raise ValueError("k must be non-negative")

    if k == 0 or not nums:
        return []

    counts = Counter(nums)
    # Sort by frequency descending (-count), then by value ascending (num).
    ranked = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [num for num, _ in ranked[:k]]

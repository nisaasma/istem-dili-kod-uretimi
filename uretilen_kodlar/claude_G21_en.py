from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Return the k most frequent elements in nums.

    The result is ordered by frequency, highest first. When two elements
    have the same frequency, the smaller number comes first.

    Raises:
        TypeError: if nums is not a list, if any element of nums is not an
                   int, if k is not an int, or if k is negative.
                   bool is rejected for both nums elements and k, even
                   though bool is a subclass of int.
    """
    # Validate nums
    if not isinstance(nums, list):
        raise TypeError("nums must be a list of integers")
    for x in nums:
        if not isinstance(x, int) or isinstance(x, bool):
            raise TypeError("all elements of nums must be integers")

    # Validate k
    if not isinstance(k, int) or isinstance(k, bool):
        raise TypeError("k must be an integer")
    if k < 0:
        raise TypeError("k must be non-negative")

    counts = Counter(nums)
    # Sort by descending frequency, then by ascending value
    ordered = sorted(counts, key=lambda n: (-counts[n], n))
    return ordered[:k]
from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or not all(
        type(x) is int for x in nums
    ):
        raise TypeError("nums must be a list of integers.")

    if type(k) is not int:
        raise TypeError("k must be an integer.")

    if k < 0:
        raise ValueError("k must be non-negative.")

    if k == 0 or not nums:
        return []

    counts = Counter(nums)
    # Sıklığa göre azalan (-count), eşitlikte sayıya göre artan (+num) sıralama
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))

    return [num for num, _ in sorted_items[:k]]

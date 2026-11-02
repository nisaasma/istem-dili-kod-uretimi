from collections import Counter

def top_k_frequent(nums: list[int], k: int) -> list[int]:
    if not isinstance(nums, list) or not isinstance(k, int):
        raise TypeError("Geçersiz girdi tipi.")
    counts = Counter(nums)
    sorted_items = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
    return [item[0] for item in sorted_items[:k]]
from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    """Return True if `first` and `second` are anagrams of each other.

    Spaces are ignored and the comparison is case-insensitive.
    Two empty strings are anagrams.

    Raises:
        TypeError: if either argument is not a string.
    """
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both arguments must be strings.")

    normalized_first = first.replace(" ", "").lower()
    normalized_second = second.replace(" ", "").lower()

    return Counter(normalized_first) == Counter(normalized_second)
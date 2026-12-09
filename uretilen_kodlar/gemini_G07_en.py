from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both arguments must be strings.")

    first_chars = Counter(ch.lower() for ch in first if not ch.isspace())
    second_chars = Counter(ch.lower() for ch in second if not ch.isspace())

    return first_chars == second_chars

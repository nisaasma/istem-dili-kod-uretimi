from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both 'first' and 'second' must be strings.")

    first_chars = [ch.lower() for ch in first if not ch.isspace()]
    second_chars = [ch.lower() for ch in second if not ch.isspace()]

    return Counter(first_chars) == Counter(second_chars)

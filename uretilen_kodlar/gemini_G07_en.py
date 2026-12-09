from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both 'first' and 'second' must be strings.")

    first_letters = Counter(ch.lower() for ch in first if ch.isalpha())
    second_letters = Counter(ch.lower() for ch in second if ch.isalpha())

    return first_letters == second_letters

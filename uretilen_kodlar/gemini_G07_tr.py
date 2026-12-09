from collections import Counter


def is_anagram(first: str, second: str) -> bool:
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both 'first' and 'second' must be strings.")

    first_letters = [ch.casefold() for ch in first if ch.isalpha()]
    second_letters = [ch.casefold() for ch in second if ch.isalpha()]

    return Counter(first_letters) == Counter(second_letters)

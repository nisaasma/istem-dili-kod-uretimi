def is_anagram(first: str, second: str) -> bool:
    if not isinstance(first, str) or not isinstance(second, str):
        raise TypeError("Both inputs must be strings")

    first = first.replace(" ", "").lower()
    second = second.replace(" ", "").lower()

    return sorted(first) == sorted(second)
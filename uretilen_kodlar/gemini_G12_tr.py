def longest_common_prefix(words: list) -> str:
    if not isinstance(words, list):
        raise TypeError("words must be a list of strings.")

    for word in words:
        if not isinstance(word, str):
            raise TypeError("All elements in words must be strings.")

    if not words:
        return ""

    shortest = min(words, key=len)

    for i, char in enumerate(shortest):
        for word in words:
            if word[i] != char:
                return shortest[:i]

    return shortest

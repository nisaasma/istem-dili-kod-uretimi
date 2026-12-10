def longest_common_prefix(words: list) -> str:
    if not isinstance(words, list):
        raise TypeError("Input must be a list")

    if any(not isinstance(word, str) for word in words):
        raise TypeError("All elements must be strings")

    if not words:
        return ""

    prefix = words[0]

    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix
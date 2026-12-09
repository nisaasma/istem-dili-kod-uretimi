def longest_common_prefix(words: list) -> str:
    if not isinstance(words, list):
        raise TypeError("Input must be a list of strings.")

    for item in words:
        if not isinstance(item, str):
            raise TypeError("All elements in the list must be strings.")

    if not words:
        return ""

    prefix = words[0]
    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix

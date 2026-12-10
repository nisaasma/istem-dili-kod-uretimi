def longest_common_prefix(words: list) -> str:
    if not isinstance(words, list):
        raise TypeError("Girdi bir liste olmalıdır.")

    if any(not isinstance(word, str) for word in words):
        raise TypeError("Listedeki tüm elemanlar string olmalıdır.")

    if not words:
        return ""

    prefix = words[0]

    for word in words[1:]:
        while not word.startswith(prefix):
            prefix = prefix[:-1]

            if not prefix:
                return ""

    return prefix
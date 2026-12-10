def longest_common_prefix(words: list) -> str:
    """Return the longest common prefix shared by all strings in `words`.

    Comparison is case-sensitive. Returns "" for an empty list or when
    there is no common prefix.

    Raises:
        TypeError: if `words` is not a list or any element is not a string.
    """
    if not isinstance(words, list):
        raise TypeError("words must be a list")
    for w in words:
        if not isinstance(w, str):
            raise TypeError("all elements of words must be strings")

    if not words:
        return ""

    # In sorted order, the first and last strings differ the most.
    # Their common prefix is therefore the common prefix of the whole list.
    first, last = min(words), max(words)
    i = 0
    limit = min(len(first), len(last))
    while i < limit and first[i] == last[i]:
        i += 1
    return first[:i]
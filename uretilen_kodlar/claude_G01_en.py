def count_words(text: str) -> int:
    """Return the number of whitespace-separated words in text.

    Words are separated by one or more whitespace characters (spaces,
    tabs, newlines, etc.). Leading and trailing whitespace is ignored.
    An empty or whitespace-only string returns 0.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, not {type(text).__name__}")
    return len(text.split())
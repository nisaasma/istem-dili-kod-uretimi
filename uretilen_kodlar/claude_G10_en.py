from collections import Counter


def most_frequent_word(text: str) -> str:
    """Return the most frequent word in text, in lowercase.

    Words are separated by runs of whitespace, and case is ignored.
    When several words share the highest count, the alphabetically
    first one is returned.

    Raises:
        TypeError: if text is not a string.
        ValueError: if text is empty or contains only whitespace.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, not {type(text).__name__}")

    words = text.lower().split()  # split() with no argument handles any run of whitespace
    if not words:
        raise ValueError("text must contain at least one word")

    counts = Counter(words)
    # Highest count first (negated), then alphabetical order to break ties.
    return min(counts, key=lambda word: (-counts[word], word))
def reverse_words(sentence: str) -> str:
    """Return the words of `sentence` in reverse order.

    Words are separated by one or more whitespace characters. The result
    has single spaces between words and no leading or trailing spaces.
    Returns an empty string for empty or whitespace-only input.

    Raises:
        TypeError: If `sentence` is not a string.
    """
    if not isinstance(sentence, str):
        raise TypeError(
            f"sentence must be a str, not {type(sentence).__name__}"
        )
    return " ".join(reversed(sentence.split()))
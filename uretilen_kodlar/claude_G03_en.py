def count_vowels(text: str) -> int:
    """Return the number of vowels (a, e, i, o, u, case-insensitive) in text.

    Raises:
        TypeError: If text is not a string.
    """
    if not isinstance(text, str):
        raise TypeError(f"text must be a str, not {type(text).__name__}")

    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)
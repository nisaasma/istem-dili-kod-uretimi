def is_palindrome(text: str) -> bool:
    """Return True if text is a palindrome, ignoring case and any non-alphanumeric characters."""
    if not isinstance(text, str):
        raise TypeError(f"Expected str, got {type(text).__name__}")

    cleaned = [ch.casefold() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]
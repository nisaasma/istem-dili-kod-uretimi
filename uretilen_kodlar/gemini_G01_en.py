def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Expected 'text' to be a str.")
    return len(text.split())

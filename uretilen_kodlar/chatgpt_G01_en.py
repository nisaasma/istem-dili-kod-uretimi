def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Input must be a string")

    return len(text.split())
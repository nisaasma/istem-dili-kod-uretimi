def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Girdi bir string olmalıdır.")

    return len(text.split())
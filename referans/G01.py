def count_words(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    return len(text.split())

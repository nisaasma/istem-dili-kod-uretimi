def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalı")
    return sum(1 for c in text if c in "aeiouAEIOU")

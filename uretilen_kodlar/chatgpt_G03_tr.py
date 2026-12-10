def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Girdi bir string olmalıdır.")

    return sum(1 for char in text if char.lower() in "aeiou")
def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text bir string olmalıdır")

    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)
def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Girdi bir str olmalıdır.")

    if not text:
        return 0

    vowels = set("aeiouAEIOU")
    return sum(1 for char in text if char in vowels)

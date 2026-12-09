def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Expected text to be a string")

    vowels = set("aeiouAEIOU")
    return sum(1 for ch in text if ch in vowels)

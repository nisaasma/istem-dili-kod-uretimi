def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("text must be a string")

    vowels = set("aeiouAEIOU")
    return sum(1 for char in text if char in vowels)

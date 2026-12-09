from collections import Counter


def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Girdi bir string (str) olmalıdır.")

    words = text.lower().split()
    if not words:
        raise ValueError("Metin boş olamaz veya yalnızca boşluk karakterlerinden oluşamaz.")

    counts = Counter(words)
    most_common_word, _ = min(counts.items(), key=lambda item: (-item[1], item[0]))
    return most_common_word

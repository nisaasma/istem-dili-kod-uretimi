def most_frequent_word(text: str) -> str:
    if not isinstance(text, str):
        raise TypeError("Girdi bir string olmalıdır.")

    words = text.lower().split()

    if not words:
        raise ValueError("Metin boş veya yalnızca boşluklardan oluşamaz.")

    word_counts = {}

    for word in words:
        word_counts[word] = word_counts.get(word, 0) + 1

    max_count = max(word_counts.values())

    return min(
        word for word, count in word_counts.items()
        if count == max_count
    )
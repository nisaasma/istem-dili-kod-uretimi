def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("Girdi string olmalıdır.")
    words = sentence.strip().split()
    return " ".join(reversed(words))
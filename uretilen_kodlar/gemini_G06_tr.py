def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("Girdi bir string (str) olmalıdır.")

    words = sentence.split()
    return " ".join(reversed(words))

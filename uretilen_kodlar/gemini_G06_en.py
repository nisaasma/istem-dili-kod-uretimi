def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("Expected sentence to be a str.")

    words = sentence.split()
    return " ".join(reversed(words))

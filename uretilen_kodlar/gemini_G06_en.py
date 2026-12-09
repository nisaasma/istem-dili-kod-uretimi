def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("sentence must be a str")

    words = sentence.split()
    return " ".join(reversed(words))

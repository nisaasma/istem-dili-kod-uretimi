def reverse_words(sentence: str) -> str:
    if not isinstance(sentence, str):
        raise TypeError("sentence must be a string")

    return " ".join(sentence.split()[::-1])